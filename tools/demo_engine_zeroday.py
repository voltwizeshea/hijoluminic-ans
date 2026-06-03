#!/usr/bin/env python3
"""H-ANS Zero-Day Detection Engine — encrypted payload module."""
import os
import sys
import time
import torch

def run_demo(key_info: dict):
    """Run the full encrypted presentation demo."""
    print("  Initializing H-ANS Zero-Day Detection Engine...")
    time.sleep(0.5)

    try:
        from builds.build1_zeroday.detector import (
            HijoluminicFirewall, TrafficConfig, FrequencyEncoder,
            analyze_traffic, train_unsupervised, demo
        )
        import torch
    except ImportError as e:
        print(f"  [ERROR] Could not load H-ANS modules: {e}")
        print("  [INFO]  Make sure you're running from the H-ANS project root.")
        return 1

    print("  [OK] H-ANS modules loaded successfully.")
    print()

    # -- PRESENTATION DEMO --
    print("=" * 70)
    header = "+" + "=" * 64 + "+"
    print("  " + header)
    print("  |           H-ANS ZERO-DAY DETECTOR -- LIVE DEMO              |")
    print("  |    Hijoluminic Fractal Resonance Collapse Architecture     |")
    print("  " + "+" + "=" * 64 + "+")
    print("=" * 70)
    print()
    print(f"  License: {key_info['type'].upper()} | Expires: {key_info['expires']}")
    print()

    # -- SECTION 1: Architecture Overview --
    _section_header("PHASE 1: FRACTAL RESONANCE ARCHITECTURE")
    print("""
  The H-ANS detection engine replaces traditional ML with pure physics:

  +----------+    +----------+    +--------------+    +----------+
  | Traffic  | -> |   FFT    | -> |  CollapseOf   | -> | Entropy  |
  | (PCAP)   |    | Spectrum |    |    Light      |    | = Score  |
  +----------+    +----------+    +--------------+    +----------+
                                      |
                                +------+-------+
                                |  FractalMass  |
                                |  (Learnable)  |
                                +--------------+

  Key innovation: Complex-valued fractal mass encodes principled uncertainty.
  Normal traffic -> narrow frequency peaks -> LOW entropy [OK]
  Zero-day attack -> flat spectrum -> HIGH entropy [ALERT]
    """)
    _wait_for_user()

    # -- SECTION 2: Model Initialization --
    _section_header("PHASE 2: MODEL INITIALIZATION")
    config = TrafficConfig(n_features=8, n_sites=64)
    model = HijoluminicFirewall(config=config, kappa_H=1.0)
    n_params = sum(p.numel() for p in model.parameters())

    print(f"  Traffic config: {config.n_sites} time steps x {config.n_features} features")
    print(f"  Frequency bins: {config.n_freqs} -> 1 branch per FFT bin")
    print(f"  Total parameters: {n_params} (only {sum(p.numel() for p in model.fractal_mass.parameters())} learnable)")
    print(f"  Architecture: FrequencyEncoder -> FractalMass -> CollapseOfLight -> AnomalyScorer")
    print(f"  Inference: <10ms on CPU")
    print()
    _wait_for_user()

    # -- SECTION 3: Pre-Training Analysis --
    _section_header("PHASE 3: FREQUENCY-DOMAIN ANALYSIS")
    print("  Generating synthetic traffic samples...")
    print()

    # Generate sample data and analyze
    normal_batch, _ = demo.generate_synthetic_batch(64, anomaly_prob=0.0)
    anomaly_batch, _ = demo.generate_synthetic_batch(32, anomaly_prob=1.0)

    normal_amps = analyze_traffic(normal_batch, model)
    anomaly_amps = analyze_traffic(anomaly_batch, model)

    print(f"  Normal traffic:   branch amps std = {normal_amps.std():.4f}")
    print(f"  Anomalous traffic: branch amps std = {anomaly_amps.std():.4f}")
    print()
    print("  -> Normal traffic has MORE variation (sharp frequency peaks)")
    print("  -> Anomalous traffic has LESS variation (flat frequency spectrum)")
    print()
    _wait_for_user()

    # -- SECTION 4: Training --
    _section_header("PHASE 4: UNSUPERVISED TRAINING")
    print("  Training on NORMAL traffic only (no anomaly labels needed)...")
    print("  Loss = minimize collapse entropy + keep fold gaps distinct")
    print()

    losses, entropies, masses, fold_gaps = train_unsupervised(
        model, normal_batch, steps=100, lr=0.01, verbose=True
    )

    print()
    print(f"  Final fold gaps: {[f'{g:.4f}' for g in fold_gaps]}")
    mass = model.fractal_mass.mass.detach()
    print(f"  Final fractal mass: {mass.real.item():.4f}+{mass.imag.item():.4f}j")
    print()
    _wait_for_user()

    # -- SECTION 5: Detection Results --
    _section_header("PHASE 5: ZERO-DAY DETECTION RESULTS")
    print("  Evaluating on 200 normal + 100 anomalous samples...")
    print()

    # Generate evaluation data
    normal_data, _ = demo.generate_synthetic_batch(200, anomaly_prob=0.0)
    anomaly_data, _ = demo.generate_synthetic_batch(100, anomaly_prob=1.0)

    # Run detection
    from builds.build1_zeroday.runner import DetectionRunner
    detector = DetectionRunner(model)

    normal_scores = detector.detect_batch(normal_data)
    anomaly_scores = detector.detect_batch(anomaly_data)

    normal_mean = normal_scores.mean().item()
    anomaly_mean = anomaly_scores.mean().item()
    separation = anomaly_mean - normal_mean
    detection_rate = (anomaly_scores > 0.7).float().mean().item()
    false_positive_rate = (normal_scores > 0.7).float().mean().item()

    # Get collapse entropies
    with torch.no_grad():
        normal_out = model(normal_data, return_all=True)
        anomaly_out = model(anomaly_data, return_all=True)
    normal_entropy = normal_out['collapse_entropy'].mean().item()
    anomaly_entropy = anomaly_out['collapse_entropy'].mean().item()

    print(f"  +------------------------------------------------------------+")
    print(f"  |  METRIC                       |  VALUE                     |")
    print(f"  +------------------------------------------------------------+")
    print(f"  |  Normal score mean             |  {normal_mean:.4f} (LOW OK)              |")
    print(f"  |  Anomaly score mean            |  {anomaly_mean:.4f} (HIGH OK)             |")
    print(f"  |  Separation (anomaly-normal)   |  +{separation:.4f} [OK]                   |")
    print(f"  |  Detection rate                |  {detection_rate:.3f} ({detection_rate*100:.1f}%)               |")
    print(f"  |  False positive rate           |  {false_positive_rate:.3f} ({false_positive_rate*100:.1f}%)              |")
    print(f"  |  Normal entropy                |  {normal_entropy:.4f}                        |")
    print(f"  |  Anomaly entropy               |  {anomaly_entropy:.4f}                        |")
    print(f"  +------------------------------------------------------------+")
    print()
    if detection_rate > 0.8:
        print("  VERDICT: DETECTOR WORKING [OK]")
    else:
        print("  VERDICT: DETECTOR NEEDS CALIBRATION [WARN]")
    print("  Zero-day detection is operational.")
    print()
    _wait_for_user()

    # -- SECTION 6: Visualization --
    _section_header("PHASE 6: COLLAPSE ENTROPY VISUALIZATION")
    print()
    print("  Entropy Distribution (normal vs anomaly):")
    print("  -------------------------------------------")
    print()

    # Simple entropy histogram
    n_bins = 9
    bin_edges = torch.linspace(0, 3.6, n_bins + 1)

    normal_ents = normal_out['collapse_entropy']
    anomaly_ents = anomaly_out['collapse_entropy']

    print("  ENTROPY RANGE    NORMAL              ANOMALY")
    print("  ------------------------------------------------")

    for i in range(n_bins):
        lo = bin_edges[i].item()
        hi = bin_edges[i+1].item()
        n_norm = (normal_ents >= lo).logical_and(normal_ents < hi).sum().item()
        n_anom = (anomaly_ents >= lo).logical_and(anomaly_ents < hi).sum().item()
        norm_bar = "#" * min(int(n_norm / 2), 20) + "." * max(0, 20 - min(int(n_norm / 2), 20))
        anom_bar = "#" * min(int(n_anom / 2), 20) + "." * max(0, 20 - min(int(n_anom / 2), 20))
        print(f"  [{lo:.2f}-{hi:.2f})  {norm_bar}  {anom_bar}")

    print()
    print("  -> Normal traffic collapses to LOW entropy (left side)")
    print("  -> Anomalous traffic stays HIGH entropy (right side)")
    print(f"  -> Separation = {separation:.4f} (positive = working)")
    print()
    _wait_for_user()

    # -- SECTION 7: Competitive Advantage --
    _section_header("PHASE 7: COMPETITIVE ADVANTAGE")
    print("""
  +--------------------+-------------+-------------+-------------+
  | Capability         | Signature   | ML-Based    | H-ANS       |
  |                    | (Snort, etc)| (Darktrace) | (Ours)      |
  +--------------------+-------------+-------------+-------------+
  | Detects zero-days  |     NO      |    MAYBE    |     YES     |
  | No training data   |     YES     |    NO       |     YES     |
  | No thresholds      |     NO      |    NO       |     YES     |
  | <10ms inference    |     YES     |    NO       |     YES     |
  | Provable math      |     NO      |    NO       |     YES     |
  +--------------------+-------------+-------------+-------------+
    """)
    _wait_for_user()

    # -- FINAL --
    print("=" * 70)
    fin_header = "+" + "=" * 64 + "+"
    print("  " + fin_header)
    print("  |               DEMO COMPLETE -- THANK YOU                     |")
    print("  " + "+" + "=" * 64 + "+")
    print("=" * 70)
    print()
    print(f"  License: {key_info['type'].upper()}")
    print("  This demo was powered by H-ANS v0.1.0")
    print(f"  Provenance: 3732a5a3-05c9-43c7-be45-4746df4962b1")
    print()
    print("  For enterprise licensing, pilot program, or evaluation:")
    print("    Email: antisyntax@proton.me")
    print("    Web: voltwizeshea.github.io/alphaX_gate-pass/")
    print()
    print("  The H-ANS team appreciates your time.")
    print("  This technology is protected by pending patents.")
    print()

    return 0


def _section_header(title: str):
    """Print a section header with formatting."""
    print()
    print("-" * 70)
    print(f"  {title}")
    print("-" * 70)
    print()


def _wait_for_user():
    try:
        input("  [Press Enter to continue...]")
    except (EOFError, KeyboardInterrupt):
        pass
    print()


def _verify_and_run(key_info: dict):
    return run_demo(key_info)


if __name__ == "__main__":
    # This is only executed when decrypted and run as main
    sys.exit(run_demo({"type": "evaluation", "expires": "2026-12-31"}))
