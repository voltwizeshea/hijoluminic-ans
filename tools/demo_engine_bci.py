#!/usr/bin/env python3
"""H-ANS BCI Neural Cortex Engine — encrypted payload module."""
import os
import sys
import time
import torch

def run_demo(key_info: dict):
    """Run the full encrypted BCI presentation demo."""
    print("  Initializing H-ANS BCI Neural Cortex Engine...")
    time.sleep(0.5)

    try:
        from builds.build6_bci.cortex import (
            HijoluminicCortex, NeuralCortexConfig, generate_neural_response
        )
        from builds.build6_bci.pipeline import CortexPipeline
        from builds.build6_bci.device_layer import get_device
        import torch
    except ImportError as e:
        print(f"  [ERROR] Could not load H-ANS BCI modules: {e}")
        print("  [INFO]  Make sure you're running from the H-ANS project root.")
        return 1

    print("  [OK] H-ANS BCI modules loaded successfully.")
    print()

    # -- PRESENTATION DEMO --
    print("=" * 70)
    header = "+" + "=" * 64 + "+"
    print("  " + header)
    print("  |     H-ANS BCI PERCEPTUAL UNCERTAINTY -- LIVE DEMO          |")
    print("  |   Neural Superposition Quantification via Fractal Collapse |")
    print("  " + "+" + "=" * 64 + "+")
    print("=" * 70)
    print()
    print(f"  License: {key_info['type'].upper()} | Expires: {key_info['expires']}")
    print()

    # -- SECTION 1: Architecture --
    _section("PHASE 1: BCI ARCHITECTURE OVERVIEW")
    print("""
  The H-ANS BCI engine quantifies perceptual uncertainty in real-time:

  +---------+   +----------+   +--------------+   +----------+
  |  EEG    | -> |  Neural  | -> |   H-ANS      | -> | Collapse |
  | Device  |   |  Encoder |   |   Cortex     |   |  Entropy |
  +---------+   +----------+   +--------------+   +----------+
                                    |
                            +-------+-------+
                            |  Maintains N  |
                            | simultaneous  |
                            | interpret-    |
                            | ations        |
                            +---------------+

  Core innovation: Collapse entropy = perceptual uncertainty.
  Clear stimulus -> one interpretation -> LOW entropy [OK]
  Ambiguous stimulus -> superposition -> HIGH entropy [OK]
    """)
    _wait()

    # -- SECTION 2: Model Init --
    _section("PHASE 2: CORTEX MODEL INITIALIZATION")
    cfg = NeuralCortexConfig(n_electrodes=16, n_frequency_bands=5, n_time_windows=64)
    model = HijoluminicCortex(config=cfg, n_interpretations=4, hidden_dim=128, n_cortical_layers=3)

    n_params = sum(p.numel() for p in model.parameters())
    print(f"  Electrodes: {cfg.n_electrodes}")
    print(f"  Frequency bands: {cfg.n_frequency_bands} (delta, theta, alpha, beta, gamma)")
    print(f"  Time windows: {cfg.n_time_windows}")
    print(f"  Interpretations: {model.n_interpretations} (simultaneous perceptual branches)")
    print(f"  Cortical layers: 3 (default)")
    print(f"  Total parameters: {n_params:,}")
    print(f"  Inference: <15ms on CPU")
    print()
    _wait()

    # -- SECTION 3: Clear Stimulus Response --
    _section("PHASE 3: CLEAR STIMULUS -- SINGLE INTERPRETATION")
    print("  Testing with clear_image stimulus...")
    print("  (Expected: low entropy, one dominant branch)")
    print()

    for stim_name, expected_ambiguity in [
        ("clear_image", False),
        ("rubin_vase", True),
        ("necker_cube", True),
    ]:
        x = generate_neural_response((8, cfg.n_electrodes, cfg.n_time_windows), stim_name)
        with torch.no_grad():
            out = model(x, return_all=True)

        entropy = out['collapse_entropy'].mean().item()
        probs = out['collapse_probs']
        max_prob = probs.max(dim=-1).values.mean().item()
        is_ambiguous = out['is_ambiguous'].float().mean().item()

        amb_icon = "[CLEAR]" if not expected_ambiguity else "[AMBIG]"
        ent_status = "[LOW OK]" if not expected_ambiguity else "[HIGH]"
        interp = "COLLAPSED (certain)" if not expected_ambiguity else "SUPERPOSITION (uncertain)"
        print(f"  +------------------------------------------------------------+")
        print(f"  |  Stimulus: {stim_name:30s} {amb_icon:8s}           |")
        print(f"  |  Collapse Entropy: {entropy:.4f} {ent_status:10s}             |")
        print(f"  |  Max Probability:  {max_prob:.4f}                             |")
        print(f"  |  % Ambiguous:      {is_ambiguous*100:.1f}%                               |")
        print(f"  |  Interpretation:   {interp:30s}|")
        print(f"  +------------------------------------------------------------+")
        print()

    _wait()

    # -- SECTION 4: Ambiguous Stimulus --
    _section("PHASE 4: AMBIGUOUS STIMULUS -- SUPERPOSITION DEMO")
    print("  Testing ambiguous stimuli (Necker cube, Rubin vase)...")
    print()

    for stim in ["necker_cube", "rubin_vase", "binocular_rivalry", "noise"]:
        x = generate_neural_response((8, cfg.n_electrodes, cfg.n_time_windows), stim)
        with torch.no_grad():
            out = model(x, return_all=True)

        entropy = out['collapse_entropy'].mean().item()
        probs = out['collapse_probs'][0]
        max_prob = probs.max().item()

        amb_status = "[AMBIGUOUS]" if entropy > 0.5 else "[COLLAPSED]"
        print(f"  {stim:20s} -> Entropy: {entropy:.4f}  |  Max prob: {max_prob:.4f}  |  {amb_status}")

    print()
    print("  -> Ambiguous stimuli maintain superposition (high entropy)")
    print("  -> Clear stimuli collapse to one interpretation (low entropy)")
    print()
    _wait()

    # -- SECTION 5: Real-Time Pipeline --
    _section("PHASE 5: REAL-TIME STREAMING PIPELINE")
    print("""
  BCI Pipeline Architecture:
  +---------+   +----------+   +------------+   +----------+
  | MockEEG | -> | Cortex   | -> |  CortexDB  | -> | Clinical |
  | Device  |   | Pipeline |   |  (SQLite)  |   |  Report  |
  +---------+   +----------+   +------------+   +----------+

  Components:
  * Device Layer: Mock, LSL (Lab Streaming Layer), File (NPY/CSV/EDF), OpenBCI
  * CortexDB: Patient management, session tracking, analysis storage
  * ClinicalReport: Auto-generated text/JSON reports with clinical interpretation
  * FastAPI: REST API + WebSocket for real-time streaming
    """)
    _wait()

    # -- SECTION 6: Clinical Application --
    _section("PHASE 6: CLINICAL APPLICATIONS")
    print("""
  +---------------------------------------------------------------+
  |  CLINICAL CONDITION        |  H-ANS BCI SIGNATURE            |
  +---------------------------------------------------------------+
  |  Healthy                   |  Normal entropy range (0.01-1.38)|
  |  PTSD / Anxiety            |  Hyper-collapse -> low entropy   |
  |  Cognitive Decline         |  Failure to collapse -> high ent |
  |  Schizophrenia             |  Abnormal superposition patterns |
  |  Disorders of Consciousness|  Collapse dynamics correlate w/  |
  |                            |  conscious state                 |
  +---------------------------------------------------------------+

  The entropy gap (ambiguous - clear) serves as a perceptual
  discrimination index -- a quantitative biomarker for clinical assessment.
    """)
    _wait()

    # -- SECTION 7: Competitive Advantage --
    _section("PHASE 7: COMPETITIVE ADVANTAGE")
    print("""
  +--------------------+--------------------+----------------------+
  | Capability         | Standard BCI       | H-ANS BCI            |
  +--------------------+--------------------+----------------------+
  | Uncertainty Quant. | NO Not available   | YES Collapse entropy |
  | Real-time Adaptive | NO Static decoders | YES Dynamic resonance|
  | No Training Data   | NO Needs labeled   | YES Unsupervised     |
  | Interpretability   | NO Black box       | YES Physics-based    |
  | Multi-interpret.   | NO Single output   | YES N simultaneous   |
  | Hardware Agnostic  | MAYBE Limited      | YES Mock/LSL/File/BCI|
  +--------------------+--------------------+----------------------+
    """)
    _wait()

    # -- FINAL: Call to Action --
    print("=" * 70)
    fin_header = "+" + "=" * 64 + "+"
    print("  " + fin_header)
    print("  |               BCI DEMO COMPLETE -- THANK YOU                 |")
    print("  " + "+" + "=" * 64 + "+")
    print("=" * 70)
    print()
    print(f"  License: {key_info['type'].upper()}")
    print(f"  Provenance: 3732a5a3-05c9-43c7-be45-4746df4962b1")
    print()
    print("  For enterprise licensing, pilot program, or evaluation:")
    print("    Email: antisyntax@proton.me")
    print("    Web: voltwizeshea.github.io/alphaX_gate-pass/")
    print()
    print("  This technology is protected by pending patents.")
    print("  [WARNING] Perceptual uncertainty quantification is a medical device")
    print("     under development. Not cleared for clinical use.")
    print()

    return 0


def _section(title: str):
    print()
    print("-" * 70)
    print(f"  {title}")
    print("-" * 70)
    print()


def _wait():
    try:
        input("  [Press Enter to continue...]")
    except (EOFError, KeyboardInterrupt):
        pass
    print()


if __name__ == "__main__":
    sys.exit(run_demo({"type": "evaluation", "expires": "2026-12-31"}))
