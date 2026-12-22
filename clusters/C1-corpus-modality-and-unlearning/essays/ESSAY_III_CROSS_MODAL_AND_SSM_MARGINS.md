# Essay III: Cross-Modal Anisotropy, Speech Bridges & Recurrent SSM Margins (`PK-002`)

**Mirrors:** Chen & Li (`2612.01594`), Sun & Maier (`2612.02712`) & Gölge (2026) · **Links:** [L0](../layers/L0_elevator.md) · [L5 Proofs](../layers/L5_primary_proofs.md)

## Attention Strip (93 words)

Chen and Li (2612.01594), Sun and Maier (2612.02712), and Eren Golge (2026) test representation bridging beyond text Transformers across neural audio codecs, vision, video, 7T fMRI, and 284B-parameter LLMs. Their live speedups (17.7x LiquidCodec CPU) and 4-modality zero-pair Bures-Wasserstein bridges expose the narrow text-only scope of Atlas's local-tangent hub. Yet Golge's finding that plain Ridge beats orthogonal Procrustes on almost every EnCodec, DAC, and Mimi pair confirms Hotelling's (1936) anisotropy law on modern audio silicon, while Sun and Maier's margins weaken on recurrent SSMs (Nemotron) and require per-subject fMRI pretraining.

---

## 1. Real Engineering Wins Beyond Text (`2612.01594`, `2612.02712`)

We credit **Chen & Li (`2612.01594`, `24` pp.)** for shipping a `0.007%–0.2%`-parameter learned feedforward bridge (`1`-frame `80 ms` lookahead) that lets a frozen speech generator drive an independent acoustic decoder at **`17.7x` LiquidCodec CPU** and **`6.1–7.4x` ARM64** speedups. We likewise credit **Sun & Maier (`2612.02712`, `59` pp.)** for scaling zero-pair language-native `SO(d)` splits (`HQ = [H_s | H_p]`) and closed-form pure-text Bures–Wasserstein `N+M` bridges across `13` LLMs (`3B–284B`) and `4` modalities (vision, audio, video, 7T fMRI), explicitly probing intrinsic Riemannian Metric Similarity Analysis (`11` hits in PDF). Both push far past Atlas's text-only `<= 35B` benchmarks.

## 2. Where Rigid Orthogonal Procrustes Breaks on Silicon (`Hotelling 1936`, `NG-REC-68`)

**Eren Gölge (2026)** directly tested training-free alignment across neural audio codecs (`EnCodec`, `DAC`, `Mimi`) and found **plain Ridge beats orthogonal Procrustes on almost every pair**. This empirically parallels Hotelling (1936) CCA / anisotropic scaling (`PK-001 L5 Proof B`: `0%` OLS `lambda = 0` error vs `40.10%` orthogonal Procrustes relative SSE on `diag(10, 1)`): independently trained codecs allocate wildly unequal singular-value spectra across channels, so enforcing `R in O(d)` forces unnecessary distortion. Similarly, Chen & Li's `17.7x` win relies on a learned feedforward bridge rather than a frozen orthogonal rotation!

## 3. Recurrent SSM Weakening & Subject-Specific Biological Anchors (`NG-REC-68`)

Inside Sun & Maier (`2612.02712`), two honest boundaries converge with Atlas's own silicon breaks:
- **Recurrent SSM Margin Drop:** Alignment margins weaken on recurrent state-space architectures (`Nemotron`), paralleling Atlas's `SA3` drop across `Gemma-4-E4B` (5:1 sliding) `<->` `Qwen3.5-4B` (GatedDeltaNet: `9/12` & `7/12` at `k = 64`) and Catalan's `Qwen3-8B` reasoning cliff (`1.7%`).
- **Per-Subject Biological Anchors:** 7T fMRI bridging requires **per-subject pretraining**—confirming that biological brains do not share a universal zero-shot gauge across individuals without subject-specific coordinate charts (Riemann 1854 / Cartan 1923).
- **Homonym Hygiene:** While `2612.02712` cites Riemannian MSA (`11` hits), its single `Gower` match is **`Robert M. Gower`** (2025 Polar Express), NOT John C. Gower (1975), and Cartan holonomy, Hotelling CCA, Fisher sufficiency, and Ville sequential tests remain absent (`0/7` across C1).

## What We Cannot Say

- `certifies_zero_unknowns: false`. Matched-budget comparisons of orthogonal Procrustes, rescaled Ridge, Bures–Wasserstein, and local tangent charts across audio codecs and recurrent SSMs await `U3` and `U4`.
