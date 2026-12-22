# 60-Second Digest (`PK-002` Cluster C1: Corpus, Modality & Unlearning)

**Slide:** [Main Hub](../../../README.md) <- `L0` -> [L1 Slide Box](L1_c1_corpus_modality_slide_box.md)

Six arXiv papers (`2612.12233`, `2612.15723`, `2612.18595`, `2612.22508`, `2612.01594`, `2612.02712`), Conor Reid's *Symposion*, and Eren Gölge's audio benchmark test *Plato's Key* across disjoint corpora, synthetic facts, unlearning, vision, audio, video, and 7T fMRI.

Auditing `7` frozen PDFs (`150` pp.) plus sealed `W10-11D` silicon (`att-f5c0a4fd`) surfaces four walls:
1. **Cross-corpus screening (`NG-REC-65`):** EN↔KO (`2612.12233`) trails EN↔EN by `-16.0/-17.8 pp`, retains only `5.7%–6.6%` after joint-recall screening, and flips Kanana–Apertus; Reid's models share Qwen3.
2. **LoRA & reasoning cliffs (`NG-REC-66`):** `2612.15723` (within `Qwen3.5`) clears prereg via two-world pooling (`4B->2B` passes world 5, `1/6` single-world); live `W10-11D` cross-family extension trails shuffled null (`6.2523` vs `6.2120` NLL). In `2612.22508`, reasoning `Qwen3-8B` collapses to `1.7%` on text, and marginal `23 -> 25/59` gives paired sign-test `p >= 0.50`.
3. **Unlearning bleed (`NG-REC-67`):** `2612.18595` recovers `65.0%` GradDiff on TOFU-1B (`W10-11D` `cos = 1.0000`, donor NLL still `0.0`), yet never-exposed `retain90` jumps `0% -> 14.0%` (`7/50`, `Ville M_50 = 2,681.59 > 20` vs `2%`) and RWKU bleeds `~13%` wrong entities.
4. **Audio/SSM anisotropy (`NG-REC-68`):** Gölge shows Ridge beats Procrustes on almost every EnCodec/DAC/Mimi pair; `2612.02712` weakens on recurrent SSMs and needs per-subject 7T fMRI pretraining.

Symmetrically, Atlas lacks `1.84%`-overlap screens, pre-RLHF quarantines, 284B/4-modality bridges, and live steering (`[00]`).

## What We Cannot Say

`certifies_zero_unknowns: false`. Stage-0 `U1-U5` remain unexecuted beyond `W10-11D`.
