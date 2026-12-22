# 60-Second Digest (`PK-004` Cluster C3: Safety, Usersonas & 4-Levels)

**Slide:** [Main Hub](../../../README.md) <- `L0` -> [L1 Slide Box](L1_c3_safety_usersonas_levels_slide_box.md)

Four arXiv papers (`2612.11053` CRT, `2612.17246` Latent Knowledge, `2612.29034` Usersonas, `2612.06379` Four Levels), Claire Wang's `21` *Sciscape* reports, and community audits (`Gupta`, `Lie`, `Palnitkar`, `Meyer`, `Ng`, `Parfenov`, `Parab`) test *Plato's Key* on safety, latent beliefs, personas, and complex decisions.

Auditing `4` frozen PDFs (`249` pp.) plus sealed `W10-11C` silicon (`att-f5c0a4fd`) surfaces four walls:
1. **Safety & refusal break (`NG-REC-73`):** `2612.11053` hits `72.7%–85.3%` AdvBench yet drops to `67.3%` StrongREJECT (`62.0%` 8L, `51.4%` sans OR-Bench-80k) as gates attenuate `0.94 -> 0.45–0.70` despite `0.956–0.993` AUROC. Gupta matches single-state safety with scaling, Lie misses lie probes, Palnitkar finds guardrail erosion, and `W10-11C` (`3` models/`6` pairs) shows near-zero refusal cosines (`-0.0123..+0.0095`).
2. **Noise & outliers (`NG-REC-74`):** Wang's norm-matched noise recovers `~3/4` dark memories on 0.5–1B Qwen (`9.3%` mean key); Gemma-3-1B outliers hold `48%–98%` squared norm.
3. **Report vs reply (`NG-REC-75`):** `2612.29034` Table 38 (p. `87`, Gemma 4 31B) logs `'adult'` (`25/25`) while addressing child `46%` (Sonnet judge; `26%` GPT-5; Santa `83%` vs `51%`; `27%–46%` template warmth; `cos 0.18–0.38`).
4. **Geometric-functional split (`NG-REC-76`):** `2612.06379` value dilemmas keep `0.73–0.92` CKA at `+5.7 pp` lift while probes decode inert filler; Parfenov & Parab drop `41% -> 4.5%` at peak similarity.

Symmetrically, C3 exposes Atlas's missing noise/outlier controls, `[00]` steering gap, middle-layer bands (`Meyer`), and RWKV-7→Llama (`70.5%`, `Ng`).

## What We Cannot Say

`certifies_zero_unknowns: false`. Stage-0 `U1-U5` remain unexecuted beyond `W10-11C`.
