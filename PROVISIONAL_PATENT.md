# PROVISIONAL PATENT APPLICATION

## Fractal Resonance Collapse for Unsupervised Anomaly Detection and Perceptual Uncertainty Quantification

**Inventor:** Shea Johnstone
**Citizenship:** Canada / United States
**Correspondence Address:** [Insert mailing address for USPTO correspondence]
**Pro Se Applicant:** Yes (no attorney — micro entity filing)
**Title:** SYSTEMS AND METHODS FOR FRACTAL RESONANCE COLLAPSE IN NEURAL NETWORKS FOR UNSUPERVISED ANOMALY DETECTION AND UNCERTAINTY QUANTIFICATION

**Filing Date:** [To be filed — priority date established by this document]
**Express Mail Label:** [Optional]

**Entity Size:** Micro Entity (Qualified — see attached micro entity certification)

---

### CROSS-REFERENCE TO RELATED APPLICATIONS

Not applicable. This is the first application for this subject matter.

### STATEMENT REGARDING FEDERALLY SPONSORED RESEARCH

Not applicable.

### JOINT RESEARCH AGREEMENT

Not applicable.

### SEQUENCE LISTING

Not applicable.

---

### BACKGROUND OF THE INVENTION

#### Field of the Invention

The present invention relates generally to anomaly detection in time-series data, uncertainty quantification in neural networks, and brain-computer interfaces. More specifically, the invention relates to systems and methods that use frequency-domain analysis combined with fractal resonance collapse mechanisms to detect anomalies without requiring labeled training data, and to quantify perceptual uncertainty in neural decoding systems.

#### Description of Related Art

**Anomaly Detection.** Existing network intrusion detection systems (NIDS) fall into two categories: (1) signature-based systems that match known attack patterns and cannot detect novel (zero-day) attacks, and (2) machine learning-based systems that require large labeled datasets of both normal and anomalous traffic for training. Both approaches have fundamental limitations. Signature systems require constant updates and are evadable. ML systems require clean training data that is difficult to obtain and maintain, and often produce high false positive rates due to lack of principled uncertainty modeling.

**Neural Network Uncertainty.** Standard neural network architectures use the softmax function for classification, which is known to produce overconfident predictions even for out-of-distribution inputs (Hein et al., 2019; Guo et al., 2017). Existing approaches for uncertainty quantification, such as Monte Carlo dropout (Gal & Ghahramani, 2016) and Bayesian neural networks, require multiple forward passes or complex inference procedures. They do not provide an intrinsic, differentiable measure of uncertainty that is computed in a single forward pass.

**Brain-Computer Interface Uncertainty.** BCI decoding systems translate neural signals into commands. Current systems lack a principled mechanism for representing uncertainty about the decoded command. When the neural signal is ambiguous (e.g., during perceptual bistability or low signal-to-noise ratio conditions), standard decoders cannot distinguish between "confident about the user's intent" and "guessing," which creates safety risks in medical and prosthetic applications.

#### Summary of the Invention

The present invention provides systems, methods, and apparatus for detecting anomalies in time-series data and quantifying uncertainty using a fractal resonance collapse mechanism. The invention transforms input data into a frequency-domain representation, treats each frequency component as a branch amplitude in a quantum superposition, applies a mathematical collapse operation to obtain a probability distribution, and uses the entropy of that distribution as a measure of anomaly or uncertainty.

In one embodiment, network traffic data is processed through a short-time Fourier transform, the power spectral density is computed and normalized to form branch amplitudes, a Born-rule collapse produces a probability distribution over frequency bands, and the normalized entropy serves as an anomaly score without requiring any training data.

In another embodiment, neural signals from a brain-computer interface are encoded into a spinor field representation, processed through a two-stream neural architecture, and collapsed via fractal resonance to produce an entropy value that quantifies perceptual uncertainty. Ambiguous stimuli produce high entropy (maintaining superposition), while clear stimuli produce low entropy (collapsed to a single interpretation).

The invention has immediate commercial applications in network security (zero-day intrusion detection), clinical neuroscience (perceptual disorder diagnosis), BCI safety (confidence-weighted decoding), and any domain requiring unsupervised anomaly detection in time-series data.

---

### BRIEF DESCRIPTION OF THE DRAWINGS

**FIG. 1** illustrates the overall H-ANS two-stream architecture showing the Schr&ouml;dinger and Path Integral streams fusing at the CollapseOfLight module. (See file: `figures/fig1_architecture.pdf`)

**FIG. 2** illustrates the Zero-Day Detector results showing anomaly score separation between normal and zero-day traffic, collapse entropy comparison, and detection performance metrics. (See file: `figures/fig2_zeroday.pdf`)

**FIG. 3** illustrates the CollapseOfLight module and BCI Neural Superposition results showing perceptual uncertainty by stimulus type and clinical biomarker patterns. (See file: `figures/fig3_bci.pdf`)

**FIG. 4** illustrates the fractal mass parameterization showing uncertainty encoding via inverse fold gaps, frequency domain signatures of normal vs. anomalous traffic, Born-rule collapse distributions, and the detection phase space summary. (See file: `figures/fig4_fractal_mass.pdf`)

**FIG. 5** illustrates the path integral constructive interference mechanism showing amplitude growth during training, branch action minimization, and the quantum interference schematic. (See file: `figures/fig5_path_integral.pdf`)

---

### DETAILED DESCRIPTION

#### Overview

The present invention introduces a fundamentally new approach to detection and uncertainty quantification. Rather than learning to recognize specific patterns (as in signature-based detection) or learning a decision boundary from labeled examples (as in supervised ML), the invention uses a **fixed, physically-principled transformation** combined with a **mathematical collapse operation** inspired by quantum measurement theory.

The core insight is that the entropy of a frequency-domain collapse naturally distinguishes between structured (normal) and unstructured (anomalous) signals:

- **Structured signals** (normal network traffic, clear sensory stimuli, periodic patterns) have power concentrated in a few frequency bands. When these frequency bands are treated as quantum branches in a superposition, the collapse produces a highly peaked probability distribution with **low entropy**. This indicates confidence/certainty/normality.

- **Unstructured signals** (anomalous traffic, random noise, ambiguous stimuli) have power spread across many frequency bands. The collapse produces a near-uniform probability distribution with **high entropy**. This indicates uncertainty/anomaly.

No training data is required because the transformation is fixed and the principle is universal.

#### Mathematical Framework

Let the input signal be a time series S with N time steps and F features, represented as a tensor of shape (batch, N, F).

**Step 1: Windowing.** Apply a Hann window function w(t) = 0.5 · (1 - cos(2πt/(N-1))) to each time series to reduce spectral leakage:

S'(b, t, f) = S(b, t, f) · w(t)

**Step 2: Frequency Transformation.** Compute the real Fast Fourier Transform (FFT) along the time dimension:

X(b, k, f) = Σ_{t=0}^{N-1} S'(b, t, f) · exp(-2πi·k·t/N)

where k ∈ {0, 1, ..., N/2} indexes the N/2 + 1 unique frequency bins, and b indexes the batch.

**Step 3: Power Spectral Density.** Compute the power in each frequency bin by averaging over features:

P(b, k) = (1/F) · Σ_{f=1}^{F} |X(b, k, f)|²

**Step 4: Branch Amplitude Normalization.** Normalize the power spectrum to create branch amplitudes that sum to K (the number of branches/frequency bins):

A(b, k) = P(b, k) / Σ_{j} P(b, j) · K

This ensures that a uniform spectrum produces A(b, k) = 1 for all k, corresponding to maximum uncertainty.

**Step 5: Born-Rule Collapse.** Compute the probability distribution over branches using the Born rule:

p(b, k) = |A(b, k)|² / Σ_{j} |A(b, j)|²

**Step 6: Entropy Computation.** Compute the Shannon entropy of the probability distribution:

H(b) = - Σ_{k} p(b, k) · log₂(p(b, k))

**Step 7: Normalized Anomaly Score.** Normalize by the maximum possible entropy (uniform distribution over K branches):

Score(b) = H(b) / log₂(K)

The Score is a dimensionless quantity in [0, 1] where:
- Score ≈ 0 indicates a highly structured, normal signal (power concentrated in one branch)
- Score ≈ 1 indicates an unstructured, anomalous signal (power evenly distributed across all branches)

#### System Architecture

The detection system consists of four modules:

1. **Traffic Capture Module** — Interfaces with network hardware or PCAP files to obtain raw packet data. Extracts per-packet features including length, inter-arrival time, protocol type, port information, and TCP flags.

2. **Feature Buffer Module** — Maintains a sliding window of the most recent N packets. When N packets have been accumulated, the buffer contents are passed to the frequency encoder.

3. **Frequency Encoder Module** — Implements Steps 1-4 above using a Hann window, real FFT, power spectral density computation, and amplitude normalization. This module contains no learnable parameters.

4. **Collapse and Scoring Module** — Implements Steps 5-7 using the Born-rule collapse and entropy-based scoring. This module contains no learnable parameters.

#### Alternative Embodiment: Fractal Resonance Enhancement

In an alternative embodiment, the collapse operation is enhanced with fractal resonance weighting. A fractal mass parameter m = (1 + Σ_f i/Δ_f) · κ_H · c² defines four fold gaps Δ_f that act as resonance frequencies. The branch amplitudes are modified by a resonance factor:

A'(b, k) = A(b, k) · R(A(b, k), Δ)

where R is a resonance function that amplifies branches whose amplitudes match the fold gaps. This embodiment adds learnable parameters (the fold gaps) while maintaining the fixed frequency-domain foundation.

#### Alternative Embodiment: Perceptual Uncertainty in BCI

In another embodiment, the input is neural signal data from a brain-computer interface rather than network traffic. The neural signals are processed through a two-stream neural architecture:

1. **Schrödinger Stream**: A local field evolution that processes neural signals through a series of linear operators with nonlinear activations, producing a spinor field representation.

2. **Path Integral Stream**: A global evaluation that generates multiple interpretation "branches" and computes trajectory actions for each branch.

The two streams are fused at the CollapseOfLight module, which produces a probability distribution over interpretations. The entropy of this distribution quantifies perceptual uncertainty: clear sensory inputs collapse to a single interpretation (low entropy), while ambiguous inputs remain in superposition (high entropy).

---

### CLAIMS

**What is claimed is:**

**Claim 1.** A method for detecting anomalies in time-series data, comprising:

(a) receiving a time-series input signal having a plurality of time steps and a plurality of feature dimensions;

(b) applying a window function to said input signal to reduce spectral leakage;

(c) computing a frequency-domain representation of said windowed input signal via a Fourier transform;

(d) computing a power spectral density from said frequency-domain representation by averaging over said feature dimensions;

(e) normalizing said power spectral density to produce a plurality of branch amplitudes;

(f) applying a Born-rule collapse operation to said branch amplitudes to obtain a probability distribution over said branches;

(g) computing an entropy of said probability distribution; and

(h) generating an anomaly score based on said entropy, wherein higher entropy indicates higher likelihood of anomalous input.

**Claim 2.** The method of claim 1, wherein said window function is a Hann window.

**Claim 3.** The method of claim 1, wherein said Fourier transform is a real Fast Fourier Transform.

**Claim 4.** The method of claim 1, wherein said anomaly score is computed as the normalized entropy H / log(N), where H is said entropy and N is the number of branches.

**Claim 5.** The method of claim 1, wherein said time-series input signal is network traffic data.

**Claim 6.** The method of claim 5, wherein said network traffic data comprises per-packet features selected from the group consisting of: packet length, inter-arrival time, protocol type, source port, destination port, TCP flags, and combinations thereof.

**Claim 7.** The method of claim 1, wherein said time-series input signal is neural signal data from a brain-computer interface.

**Claim 8.** A system for anomaly detection, comprising:

(a) a data capture module that receives time-series input data;

(b) a frequency encoder that converts said input data into branch amplitudes via a Fourier transform and power spectral density computation;

(c) a collapse module that applies a Born-rule collapse to said branch amplitudes to produce a probability distribution;

(d) a scoring module that computes an entropy of said probability distribution and generates an anomaly score; and

(e) an alerting module that generates an alert when said anomaly score exceeds a threshold.

**Claim 9.** The system of claim 8, wherein said frequency encoder, collapse module, and scoring module contain no learnable parameters.

**Claim 10.** The system of claim 8, further comprising a fractal mass module that defines a set of resonance frequencies, and wherein said collapse module applies a fractal resonance weighting to said branch amplitudes before said Born-rule collapse.

**Claim 11.** A method for quantifying uncertainty in a neural network output, comprising:

(a) receiving an input signal;

(b) encoding said input signal into a spinor field representation having a plurality of components;

(c) processing said spinor field through a first stream that evolves said field through local operators;

(d) processing said spinor field through a second stream that generates a plurality of interpretation branches and evaluates trajectories for each branch;

(e) fusing said first and second streams at a collapse point to produce a probability distribution over said interpretation branches; and

(f) computing an entropy of said probability distribution as a measure of uncertainty.

**Claim 12.** The method of claim 11, wherein said entropy is used as a measure of perceptual uncertainty in a brain-computer interface decoding system.

**Claim 13.** The method of claim 11, further comprising computing a complex-valued fractal mass parameter m = (1 + Σ_f i/Δ_f) · κ_H · c², wherein Δ_f are learned fold-gap parameters and the positive imaginary part encodes irreducible uncertainty.

**Claim 14.** The method of claim 1, further comprising tuning a set of fractal fold-gap parameters by minimizing the entropy of normal input signals in an unsupervised training procedure.

**Claim 15.** A computer-readable medium storing instructions that, when executed, cause a processor to perform the method of claim 1.

---

### ABSTRACT OF THE DISCLOSURE

A system and method for unsupervised anomaly detection and uncertainty quantification using fractal resonance collapse. Input time-series data is transformed to the frequency domain via a Fast Fourier Transform. The power spectral density is computed and normalized to form branch amplitudes in a quantum superposition. A Born-rule collapse produces a probability distribution over frequency branches, and the entropy of this distribution serves as a normalized anomaly score operating in the range [0, 1]. Structured signals (normal traffic, clear sensory stimuli) produce concentrated frequency spectra resulting in low entropy. Unstructured signals (anomalous traffic, ambiguous stimuli) produce broad spectra resulting in high entropy. The method requires no training data and contains no learned parameters in its base embodiment. Alternative embodiments incorporate learnable fractal resonance parameters and two-stream neural architectures for brain-computer interface uncertainty quantification.

---

### APPENDIX: MICRO ENTITY CERTIFICATION

[To be completed — Applicant qualifies as a micro entity under 37 CFR 1.29 because:

- Applicant has not been named as an inventor on more than four previously filed U.S. non-provisional patent applications
- Applicant's gross income does not exceed three times the median household income
- The invention has not been assigned to an entity with gross income exceeding that threshold
- Applicant is not under an obligation to assign the invention to such an entity]

---

*This document constitutes a Provisional Patent Application under 35 U.S.C. § 111(b). All rights reserved. This document is intended to establish a date of invention and priority for patent purposes. No license, express or implied, is granted for any commercial use.*

*Date of preparation: June 2, 2026*
*Date of first reduction to practice: June 2, 2026*
