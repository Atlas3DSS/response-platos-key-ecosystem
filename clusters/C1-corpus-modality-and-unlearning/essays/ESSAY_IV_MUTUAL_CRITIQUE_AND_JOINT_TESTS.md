# Essay IV: Mutual Critique & Pre-Registered Joint Tests U1-U5 (`PK-002`)

**Mirrors:** Mutual Critique & Stage-0 Prereg · **Links:** [L0](../layers/L0_elevator.md) · [PREREG](../prereg/PREREG_C1_CORPUS_MODALITY_UNLEARNING_DELTA.json)

## Attention Strip (103 words)

Auditing Cluster C1 alongside Atlas under symmetric M97 anti-chronocentrism exposes complementary blind spots. Cluster C1 pushes far beyond shared English Transformers into 1.84%-overlap Korean corpora, quarantined pre-RLHF historical texts, unlearning audits, 17.7x speech bridges, and 284B 4-modality Bures-Wasserstein transport—directly rebuking Atlas's narrow text-only scope and unverified [00] live steering. Yet C1 suffers 5.7%-6.6% screening bias, W10-11D cross-family shuffled-null failure on synthetic LoRA facts, 14.0% retain90 unlearning bleed, 1.7% Qwen3-8B reasoning collapse, paired sign-test p >= 0.50 visual deltas, audio Procrustes losses to Ridge, and SSM weakening. Five locked Stage-0 gates (U1-U5) test both symmetrically.

---

## 1. Symmetric Critique Summary

1. **Corpus Isolation vs Conditional Screening (`NG-REC-65`).** Fung & Omidvar (`1.84%` overlap) and Reid (pre-RLHF quarantine) beat Atlas's shared-corpus English evaluation, yet `5.7%–6.6%` recall screening, `-16.0/-17.8 pp` gaps, Kanana–Apertus flips, and Reid's shared Qwen3 base constrain universality.
2. **Live Transfer vs Causal Ownership (`NG-REC-66`, `NG-REC-67`).** Catalan (`2612.18595`, `2612.22508`) and Chen & Li (`2612.01594`) ship live generation/speedups while Atlas leaves live cross-family steering `[00]` (`0/12` `lm_head`); yet `retain90` (`0% -> 14.0%`, `Ville M_50 = 2,681.59 > 20` vs `2%`) and `W10-11D` (`6.2523` vs `6.2120` shuffled null, plus donor NLL `0.0`) prove live outputs cannot certify recipient ownership without twin and shuffled controls.
3. **Anisotropic & Recurrent Silicon Walls (`NG-REC-68`).** Gölge's audio Ridge wins, `Qwen3-8B`'s `1.7%` reasoning collapse, `Nemotron` SSM weakening, and Atlas's `SA3` (`7/12`), `GH3` (`91.0% -> 65.28%`), `Wall 2` (`0.6250` @ `N_k=128` -> `0.2812` @ `N_k=512`), and `Wall 5` (`K=2/3` `+0.07489/+0.07265`, `K=12` `+12.62598` Qwen / `+3.62951` Llama) jointly refute rigid single-chart Euclidean isometries across architectures and modalities.

## 2. Pre-Registered Stage-0 Joint Falsification Gates (`U1-U5`)

- **`U1` (Unscreened Cross-Script & Multi-Architecture Quarantine Gate — `2612.12233`, Reid vs Atlas):** Evaluate frozen maps on unscreened EN↔KO entities (no `5.7%–6.6%` joint-recall filter) and non-Qwen3 pre-RLHF pairs against shuffled-anchor nulls.
  - *Falsifies target if:* Unscreened EN↔KO transfer collapses to chance (`<= 5%`) or cross-architecture pre-RLHF swaps lose `> 20 pp` vs same-architecture Qwen3.
  - *Falsifies Atlas if:* Atlas local-tangent `O(k)` hub fails to beat global Procrustes and shuffled-anchor nulls on unscreened `1.84%`-overlap cross-script entities.
- **`U2` (Conflicting-Fact Recipient Ownership & `retain90` Bleed Gate — `2612.18595`, `2612.15723` vs `W10-11D`):** Plant conflicting synthetic facts in donor (`A`) and recipient (`B`), plus a never-exposed twin (`retain90`).
  - *Falsifies target if:* `retain90` bleed exceeds `2 pp` over chance (`M_t >= 20`) OR cross-family synthetic LoRA transfer fails to beat shuffled-donor null (repeating `W10-11D`).
  - *Falsifies Atlas if:* Atlas local-tangent unlearning/imprinting triggers `> 2 pp` `retain90` donor bleed or fails live conflicting-fact recipient ownership.
- **`U3` (Reasoning-Model & Hybrid/SSM Live Steering Gate — `2612.22508`, `2612.02712` vs Atlas `SA3`/`[00]`):** Execute blind live logit steering into reasoning-tuned `Qwen3-8B`, recurrent SSM (`Nemotron`), and `Gemma-4-E4B <-> Qwen3.5-4B` with zero test-set layer sweeps.
  - *Falsifies target if:* Single-chart global Procrustes / `SO(d)` splits stay `< 25%` on `Qwen3-8B` or drop `> 15 pp` on recurrent SSMs vs dense Transformers.
  - *Falsifies Atlas if:* Atlas multi-chart local tangent steering fails `>= 25%` live steering into `Qwen3-8B` or `< 85%` on hybrid `Gemma-4 <-> Qwen3.5`.
- **`U4` (Anisotropic Multimodal Ridge vs Orthogonal vs Bures–Wasserstein Gate — `2612.01594`, `2612.02712`, Gölge):** Compare norm-rescaled Ridge, orthogonal Procrustes, Bures–Wasserstein, and local tangent charts at matched parameter/anchor budgets across EnCodec/DAC/Mimi audio, vision (`N >= 200` unseen images), and cross-subject 7T fMRI.
  - *Falsifies target if:* Visual-shift improvement remains statistically null (`p >= 0.05`) at `N >= 200`, or orthogonal Procrustes trails rescaled Ridge on `>= 75%` of audio/vision pairs.
  - *Falsifies Atlas if:* Local `O(k)` orthogonal charts trail global rescaled Ridge or Bures–Wasserstein on `>= 50%` of cross-modal pairs.
- **`U5` (End-to-End Pipeline Wall-Plug Cost & Lookahead Gate — `2612.01594` vs Atlas `Study 1253/1339`):** Measure full lifecycle Joules, latency, and quality across speech bridging (`80 ms` lookahead), calibration fitting, and quantized INT4/3-bpw decoding.
  - *Falsifies target if:* Amortization of feedforward/fMRI bridge pretraining fails break-even over `<= 1,000` inferences or degrades WER/MOS `> 5%` under INT4.
  - *Falsifies Atlas if:* Local-tangent routing + calibration overhead eats `>= 50%` of gross inference savings.

## What We Cannot Say

- `certifies_zero_unknowns: false`. `U1-U5` remain pre-registered at Stage-0 (`M_0 = 1.0`) beyond sealed `W10-11D`.
