#!/usr/bin/env python3
"""
H-ANS API Gateway — Production API with key auth for both Zero-Day and BCI models.

Run:
  python tools/api_gateway.py

Test:
  export HANS_API_KEY="sk-ans-xxxxxxxx..."
  curl http://localhost:8080/v1/status -H "Authorization: Bearer $HANS_API_KEY"
  curl -X POST http://localhost:8080/v1/analyze -H "Authorization: Bearer $HANS_API_KEY" \
    -H "Content-Type: application/json" -d '{"traffic": [[0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8]]}'
"""

import sys
import os
import time
import json
import math

# Ensure project root is on path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from tools import manage_keys

import torch

# ─── FastAPI ──────────────────────────────────────────────────────────────
try:
    from fastapi import FastAPI, HTTPException, Request, Depends
    from fastapi.middleware.cors import CORSMiddleware
    from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
    from pydantic import BaseModel, Field
    import uvicorn
except ImportError as e:
    print(f"[ERROR] Missing dependency: {e}")
    print("Install with: pip install fastapi uvicorn pydantic")
    sys.exit(1)

# ─── App Setup ───────────────────────────────────────────────────────────

app = FastAPI(
    title="H-ANS API Gateway",
    description="AI-native API for Zero-Day Intrusion Detection and BCI Perceptual Uncertainty Quantification.\n\n"
                "Authentication: Bearer token in Authorization header.\n"
                "Get a key: python tools/manage_keys.py generate --name 'My Company' --tier pro",
    version="0.1.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

security = HTTPBearer(auto_error=False)

# ─── Auth Dependency ──────────────────────────────────────────────────────

async def require_key(credentials: HTTPAuthorizationCredentials = Depends(security)):
    """Dependency that validates API key and returns key info."""
    if not credentials:
        raise HTTPException(status_code=401, detail="Missing Authorization header")

    auth_header = f"Bearer {credentials.credentials}"
    result = manage_keys.validate_key(auth_header)

    if not result["valid"]:
        raise HTTPException(status_code=403, detail=result.get("error", "Invalid API key"))

    return result


async def optional_key(credentials: HTTPAuthorizationCredentials = Depends(security)):
    """Dependency that optionally validates key — for status endpoints."""
    if not credentials:
        return {"valid": False, "tier": "none", "models": []}

    auth_header = f"Bearer {credentials.credentials}"
    result = manage_keys.validate_key(auth_header)
    return result


# ─── Global Model Instances (lazy loaded) ────────────────────────────────

_zeroday_model = None
_zeroday_config = None
_bci_model = None
_bci_config = None
_start_time = time.time()


def get_zeroday_model():
    global _zeroday_model, _zeroday_config
    if _zeroday_model is None:
        print("  [INIT] Loading Zero-Day Detector model...")
        from builds.build1_zeroday.detector import HijoluminicFirewall, TrafficConfig
        _zeroday_config = TrafficConfig(n_features=8, n_sites=64)
        _zeroday_model = HijoluminicFirewall(config=_zeroday_config, kappa_H=1.0)
        print(f"  [OK] Zero-Day model loaded ({sum(p.numel() for p in _zeroday_model.parameters())} params)")
    return _zeroday_model, _zeroday_config


def get_bci_model():
    global _bci_model, _bci_config
    if _bci_model is None:
        print("  [INIT] Loading BCI Cortex model...")
        from builds.build6_bci.cortex import HijoluminicCortex, NeuralCortexConfig, generate_neural_response
        _bci_config = NeuralCortexConfig(n_electrodes=16, n_frequency_bands=5, n_time_windows=64)
        _bci_model = HijoluminicCortex(config=_bci_config, n_interpretations=4, hidden_dim=128, n_cortical_layers=3)
        print(f"  [OK] BCI model loaded ({sum(p.numel() for p in _bci_model.parameters())} params)")
    return _bci_model, _bci_config


# ─── Logging Middleware ───────────────────────────────────────────────────

@app.middleware("http")
async def log_usage(request: Request, call_next):
    """Log API usage for authenticated requests."""
    start = time.time()
    response = await call_next(request)
    elapsed = int((time.time() - start) * 1000)

    # Log if authenticated
    auth = request.headers.get("authorization", "")
    if auth.startswith("Bearer "):
        key_hash = hashlib_tmp(auth[7:])
        prefix = auth[7:16] if len(auth) > 16 else auth[7:]
        # We use a simple lightweight log
        try:
            manage_keys.log_usage(
                key_hash=key_hash,
                key_prefix=prefix,
                endpoint=request.url.path,
                response_time_ms=elapsed,
                status_code=response.status_code,
            )
        except Exception:
            pass  # Don't fail requests on logging errors

    return response


def hashlib_tmp(key: str) -> str:
    import hashlib
    return hashlib.sha256(key.encode()).hexdigest()


# ═══════════════════════════════════════════════════════════════════════════
# ZERO-DAY DETECTOR ENDPOINTS
# ═══════════════════════════════════════════════════════════════════════════

class AnalyzeRequest(BaseModel):
    traffic: list = Field(..., description="Nested list of traffic data: shape (batch, sites, features) or (sites, features)")
    threshold: float = Field(0.5, description="Anomaly threshold (0-1)", ge=0, le=1)


class AnalyzeResponse(BaseModel):
    scores: list
    entropies: list
    anomaly_count: int
    total_samples: int
    max_entropy: float
    model: str = "HijoluminicFirewall-v0.1.0"


@app.get("/v1/status", tags=["System"])
async def get_status(key_info: dict = Depends(optional_key)):
    """Health check and model status (auth optional)."""
    uptime = time.time() - _start_time
    model, config = get_zeroday_model()
    return {
        "status": "operational",
        "version": "0.1.0",
        "uptime_seconds": round(uptime, 1),
        "uptime_human": f"{int(uptime // 3600)}h {int((uptime % 3600) // 60)}m {int(uptime % 60)}s",
        "models": {
            "zeroday": {
                "status": "loaded" if _zeroday_model is not None else "not_loaded",
                "parameters": sum(p.numel() for p in model.parameters()),
                "architecture": "FFT -> Frequency Bins -> CollapseOfLight -> Entropy -> Score",
            },
            "bci": {
                "status": "loaded" if _bci_model is not None else "not_loaded",
                "parameters": sum(p.numel() for p in get_bci_model()[0].parameters()),
                "architecture": "EEG -> Neural Encoder -> H-ANS Cortex -> Collapse Entropy",
            },
        },
        "authenticated": key_info.get("valid", False),
        "tier": key_info.get("tier", "none"),
    }


@app.post("/v1/analyze", tags=["Zero-Day Detector"],
          response_model=AnalyzeResponse,
          summary="Analyze network traffic for zero-day anomalies")
async def analyze_traffic(
    request: AnalyzeRequest,
    key_info: dict = Depends(require_key),
):
    """
    Detect zero-day intrusions using fractal resonance collapse.

    **Input:** Traffic data as nested list.
    - Shape can be (batch, sites, features) or (sites, features)
    - Expected: sites=64, features=8

    **Output:** Per-sample anomaly scores and collapse entropies.
    - Score > 0.5 = anomalous
    - Entropy = collapse uncertainty (higher = more anomalous)

    **Rate limits:** Based on your API key tier.
    """
    # Check model access
    if "zeroday" not in key_info.get("models", []):
        raise HTTPException(status_code=403, detail="Your API key tier does not include Zero-Day model access")

    model, config = get_zeroday_model()

    try:
        data = torch.tensor(request.traffic, dtype=torch.float32)
        if data.dim() == 2:
            data = data.unsqueeze(0)
        if data.dim() != 3:
            raise ValueError(f"Expected 2D or 3D tensor, got shape {list(data.shape)}")

        # Pad/truncate to expected dimensions
        B, S, F = data.shape
        if S != config.n_sites or F != config.n_features:
            data = data[:, :config.n_sites, :config.n_features]
            if data.shape[1] < config.n_sites:
                pad = config.n_sites - data.shape[1]
                data = torch.cat([data, torch.zeros(B, pad, config.n_features)], dim=1)
            if data.shape[2] < config.n_features:
                pad = config.n_features - data.shape[2]
                data = torch.cat([data, torch.zeros(B, config.n_sites, pad)], dim=2)

        with torch.no_grad():
            out = model(data, return_all=True)
            scores = out['scores'].tolist()
            entropies = out['entropy'].tolist()

        return {
            "scores": scores,
            "entropies": entropies,
            "max_entropy": round(math.log(config.n_branches), 4),
            "anomaly_count": sum(1 for s in scores if s > request.threshold),
            "total_samples": len(scores),
            "model": "HijoluminicFirewall-v0.1.0",
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


# ═══════════════════════════════════════════════════════════════════════════
# BCI CORTEX ENDPOINTS
# ═══════════════════════════════════════════════════════════════════════════

class CortexAnalyzeRequest(BaseModel):
    eeg: list = Field(..., description="EEG data: shape (batch, electrodes, time_windows) or (electrodes, time_windows)")
    stimulus: str = Field("default", description="Stimulus type hint (optional): 'clear_image', 'rubin_vase', 'necker_cube', 'binocular_rivalry', 'noise'")


class CortexAnalyzeResponse(BaseModel):
    interpretations: list
    collapse_entropy: float
    is_ambiguous: bool
    max_probability: float
    n_interpretations: int
    model: str = "HijoluminicCortex-v0.1.0"


@app.post("/v1/cortex/analyze", tags=["BCI Cortex"],
          response_model=CortexAnalyzeResponse,
          summary="Analyze EEG data for perceptual uncertainty")
async def analyze_cortex(
    request: CortexAnalyzeRequest,
    key_info: dict = Depends(require_key),
):
    """
    Quantify perceptual uncertainty from EEG data.

    **Input:** EEG data as nested list.
    - Shape can be (batch, electrodes, time_windows) or (electrodes, time_windows)
    - Expected: electrodes=16, time_windows=64

    **Output:** N simultaneous interpretations with probabilities, collapse entropy.
    - Low entropy = certain (clear stimulus)
    - High entropy = uncertain (ambiguous stimulus)

    **Rate limits:** Based on your API key tier.
    """
    if "bci" not in key_info.get("models", []):
        raise HTTPException(status_code=403, detail="Your API key tier does not include BCI model access")

    model, config = get_bci_model()

    try:
        data = torch.tensor(request.eeg, dtype=torch.float32)
        if data.dim() == 2:
            data = data.unsqueeze(0)
        if data.dim() != 3:
            raise ValueError(f"Expected 2D or 3D tensor, got shape {list(data.shape)}")

        # Pad/truncate to expected dimensions
        B, E, T = data.shape
        if E != config.n_electrodes or T != config.n_time_windows:
            data = data[:, :config.n_electrodes, :config.n_time_windows]
            if data.shape[1] < config.n_electrodes:
                pad = config.n_electrodes - data.shape[1]
                data = torch.cat([data, torch.zeros(B, pad, data.shape[2])], dim=1)
            if data.shape[2] < config.n_time_windows:
                pad = config.n_time_windows - data.shape[2]
                data = torch.cat([data, torch.zeros(B, config.n_electrodes, pad)], dim=2)

        with torch.no_grad():
            out = model(data, return_all=True)

        # Per-sample results
        entropies = out['collapse_entropy'].tolist()
        probs = out['interpretation_probs']
        ambiguous = out['is_ambiguous'].tolist()

        interpretations = []
        for i in range(len(entropies)):
            interpretations.append({
                "sample": i,
                "collapse_entropy": round(entropies[i], 4),
                "is_ambiguous": bool(ambiguous[i]),
                "interpretation_probs": [round(float(p), 4) for p in probs[i]],
            })

        # Aggregate
        mean_entropy = float(out['collapse_entropy'].mean().item())
        is_amb = bool(out['is_ambiguous'].float().mean().item() > 0.5)
        max_prob = float(probs.max(dim=-1).values.mean().item())

        return {
            "interpretations": interpretations,
            "collapse_entropy": round(mean_entropy, 4),
            "is_ambiguous": is_amb,
            "max_probability": round(max_prob, 4),
            "n_interpretations": model.n_interpretations,
            "model": "HijoluminicCortex-v0.1.0",
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/v1/cortex/status", tags=["BCI Cortex"])
async def cortex_status(
    key_info: dict = Depends(require_key),
):
    """BCI Cortex model status and configuration."""
    if "bci" not in key_info.get("models", []):
        raise HTTPException(status_code=403, detail="Your API key tier does not include BCI model access")

    model, config = get_bci_model()

    return {
        "model": "HijoluminicCortex",
        "version": "0.1.0",
        "parameters": sum(p.numel() for p in model.parameters()),
        "config": {
            "n_electrodes": config.n_electrodes,
            "n_frequency_bands": config.n_frequency_bands,
            "n_time_windows": config.n_time_windows,
            "n_interpretations": model.n_interpretations,
        },
        "inference": "<15ms on CPU",
    }


# ═══════════════════════════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════════════════════════

def main():
    port = int(os.environ.get("HANS_API_PORT", 8080))
    host = os.environ.get("HANS_API_HOST", "0.0.0.0")

    print("=" * 60)
    print("  H-ANS API Gateway")
    print("=" * 60)
    print(f"  Endpoints:")
    print(f"    GET  /v1/status           - Health check (auth optional)")
    print(f"    POST /v1/analyze          - Zero-Day traffic analysis")
    print(f"    GET  /v1/cortex/status    - BCI cortex status")
    print(f"    POST /v1/cortex/analyze   - BCI perceptual uncertainty")
    print(f"    GET  /docs                - Swagger UI")
    print(f"    GET  /redoc               - ReDoc UI")
    print(f"  Listening: http://{host}:{port}")
    print(f"  Keys:     python tools/manage_keys.py generate --name 'Partner' --tier pro")
    print("=" * 60)

    uvicorn.run(app, host=host, port=port, log_level="info")


if __name__ == "__main__":
    main()
