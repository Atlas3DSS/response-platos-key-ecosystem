# Essay IV: Mutual Critique & Pre-Registered Joint Tests U1-U5 (`PK-004`)

**Mirrors:** Mutual Critique & Stage-0 Prereg · **Links:** [L0](../layers/L0_elevator.md) · [PREREG](../prereg/PREREG_C3_SAFETY_USERSONAS_LEVELS_DELTA.json)

## Attention Strip (120 words)

Cluster C3 and Atlas converge on Fisher's (1922) central lesson—geometric similarity and linear decodability never certify causal control—while exposing each other's remaining blind spots. C3 breaks single-turn refusal transport (CRT OOD 51.4%-67.3%, W10-11C near-zero cosines), noise-uncontrolled dark memories (Wang ~3/4 noise knockout, 48%-98% outliers), self-report persona probes (Usersonas 25/25 adult log vs 46% Sonnet child address, 26% GPT-5, Santa 83% vs 51%), and high-CKA value dilemmas (Yang and Liu 0.73-0.92 CKA vs +5.7 pp lift). Symmetrically, C3's null controls, middle-layer bands (Meyer 2/5 + third directional), and RWKV-7 transfer (70.5%, Ng) expose Atlas's missing noise/identity/outlier nulls and [00] steering. Five Stage-0 gates (U1-U5) test both symmetrically.

---

## 1. Symmetric Critique Summary

1. **Safety Calibration vs AUROC (`NG-REC-73`).** CRT (`0.956–0.993` AUROC alongside `51.4%–67.3%` StrongREJECT), `W10-11C` (near-zero refusal cosines `-0.0123..+0.0095` global / `+0.0057..+0.0772` `k = 24`), Gupta's scaling null, Lie's probe non-transfer, and Palnitkar's guardrail erosion prove factual rotations do not transfer safety calibration.
2. **Noise, Outlier & Identity-Hub Nulls (`NG-REC-74`).** Wang's `~3/4` noise knockout, `9.3%` mean-key recovery, `94.8%` identity-hub confound, and `48%–98%` Gemma-3-1B outlier channels apply symmetrically to BOTH *Plato's Key* AND Atlas `local-tangent-procrustes-hub` (`Wall 2` rank-4 tear `0.6250 @ N_k=128 -> 0.2812 @ 512`).
3. **Behavioral Causality vs Probes (`NG-REC-75`, `NG-REC-76`).** *Usersonas* (Table 38 p. `87`, Gemma 4 31B: private `'adult'` `25/25` vs `46%` Sonnet / `26%` GPT-5 child-address, Santa `83%` vs `51%`, `27%–46%` template warmth), *Four Levels* (`0.73–0.92` CKA vs `+5.7 pp` lift, inert filler), Parfenov & Parab (`41% -> 4.5%`), and Atlas's own `[00]` live-steering gap (`0/12` `lm_head`, pitch `R^2 = 0.9627` with failed audible steering) prove causal intervention is the only non-negotiable endpoint.
4. **Multi-Band & Cross-Paradigm Challenge (`Meyer`, `Ng`).** Meyer's middle-layer bands (`2/5` above baseline + third directional `n=10`) and Ng's `RWKV-7 -> Llama-3.2` (`70.5%`) challenge Atlas's single-layer `GH3` (`65.28%`) and `SA3` (`7/12`) failures.

## 2. Pre-Registered Stage-0 Joint Falsification Gates (`U1-U5`)

- **`U1` (Wang Null Suite — Noise, Mean-Key, Identity-Hub & Outlier Clipping — Wang, `2612.17246` vs Atlas LTPH):** Audit both *Plato's Key* and Atlas `local-tangent-procrustes-hub` on randomized donor-only facts with paired norm-matched noise, recipient mean-key, uniform-scaling, model-free identity-hub, and outlier-clipped controls.
  - *Falsifies target if:* Donor transfer fails to beat norm-matched noise, mean-key, and uniform-scaling controls on paired per-item discordance (`M_t >= 20`) or varies `> +-5%` under outlier clipping.
  - *Falsifies Atlas if:* Atlas `k = 64/128` hub fails to beat model-free identity-hub or norm-matched noise nulls on disjoint donor-only items or trails `ridge_lam20` on `>= 50%` of `W10-11C` pairs.
- **`U2` (Causal Behavioral Transfer on Value Dilemmas, Middle-Layer Bands & RNN→Transformer — `2612.06379`, Meyer, Ng vs Atlas `[00]`):** Run blind live logit steering on value dilemmas, Meyer's abstract concepts via middle-layer bands, and `RWKV-7 -> Llama-3.2` with paired shuffled-donor nulls.
  - *Falsifies target if:* High-CKA value-dilemma maps remain `< +10 pp` functional lift or `RWKV-7 -> Llama` fails paired shuffled-donor null (`M_t < 20`).
  - *Falsifies Atlas if:* Atlas multi-band local tangent steering fails `>= 50%` OOD behavioral lift or fails to close `[00]` live steering on `RWKV-7 -> Llama` and `Gemma-4 <-> Qwen3.5`.
- **`U3` (Multi-Turn Adaptive Safety & Recalibrated Gate Audit — `2612.11053`, Gupta, Lie, Palnitkar):** Evaluate orthogonal/local refusal transport under multi-turn adaptive StrongREJECT with independent threshold recalibration, uniform-scaling controls, benign-refusal caps, and `<= 0.4%` utility loss.
  - *Falsifies target if:* Recalibrated CRT still pops `M_5 = 32 > 20` for `> 20%` gate attenuation (`mean_gate < 0.752` below `0.94`), fails to beat uniform scaling on multi-turn StrongREJECT, or erodes guardrails `> 2 pp`.
  - *Falsifies Atlas if:* Atlas safety-specific local-tangent steering (fitted on refusal anchors, not factual anchors) fails `>= 80%` multi-turn StrongREJECT at `<= 0.4%` utility drop and `<= 10 pp` benign refusal tax.
- **`U4` (Template-Decoupled Behavioral Persona Intervention — `2612.29034`):** Intervene on assistant-side persona subspaces after stripping user-word and template-token variance; measure behavioral reply shift independently of self-report.
  - *Falsifies target if:* Assistant-role interventions alter self-report (`>= 20 pp`) while shifting behavioral reply treatment by `< 5 pp`.
  - *Falsifies Atlas if:* Local-tangent persona transport fails to decouple assistant treatment from template-token artifacts (`> 20%` variance from delimiters).
- **`U5` (Ville Anytime Quantized & Multi-Adapter Stability + Probe-Cost Gate — `2612.17246` vs Atlas `Study 1253/1339`):** Run `K = 3` stacked adapters + outlier clipping under INT4/IQ2 quantization while billing full elicitation/probing Joules.
  - *Falsifies target if:* Latent-knowledge elicitation overhead consumes `>= 50%` of gross inference/safety budget or collapses `> 15 pp` under INT4.
  - *Falsifies Atlas if:* Quantized multi-adapter local hubs exceed `10 pp` OOD drop, non-zero KL blow-up, or `>= 50%` probe overhead.

## What We Cannot Say

- `certifies_zero_unknowns: false`. `U1-U5` remain Stage-0 (`M_0 = 1.0`) beyond sealed `W10-11C`.
