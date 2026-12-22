# Bullion Leaf P3: Reasoning Cliffs & Cross-Modal Anisotropy (`PK-002`)

**Support Mask:** `[0, 0, 0, 1, 1, 0, 0]` (`2` Active Ridges, `5` Punched Holes) · **Source:** [RIDGE_HOLE_SUPPORT_MASK.json](RIDGE_HOLE_SUPPORT_MASK.json)

## Active Ridges

### Ridge `T4_REASONING_QWEN3_AND_SIGNTEST`
Catalan *Borrowing Eyes* (`2612.22508`) transfers VLM visual state to blind `Gemma-2-9B-it` at `39.0%` (`23/59`, `42.4%` = `25/59` with visual shift), yet p. `3` reports marginals only so exact two-sided paired sign-test satisfies `p >= 0.50` (`0.50` best-case), `Llama-3.1-8B-Inst` (`30.5%`) swept layers on the test set, and reasoning-tuned `Qwen3-8B` collapses to `1.7%` even on text (`cos 0.33` vs `81.4%` self-swap, `NG-REC-66`).

### Ridge `T5_AUDIO_RIDGE_AND_SSM_MARGINS`
Gölge (2026) finds plain Ridge beats orthogonal Procrustes on almost every EnCodec/DAC/Mimi pair (confirming Hotelling 1936 anisotropy, `40.10%` orthogonal SSE on `diag(10, 1)`). Chen & Li (`2612.01594`) reach `17.7x` LiquidCodec CPU / `6.1–7.4x` ARM64 speedups via a learned `0.007%–0.2%` feedforward speech bridge (`80 ms` lookahead), while Sun & Maier (`2612.02712`) scale zero-pair `SO(d)` + Bures–Wasserstein bridges to `284B` and `4` modalities yet lose margin on recurrent `Nemotron` SSMs and require per-subject 7T fMRI pretraining (`NG-REC-68`).

## Punched Holes

- `T1_CROSS_CORPUS_SCREENING` (`0`): routed to [Essay I](../essays/ESSAY_I_CROSS_CORPUS_AND_PRE_RLHF.md) and [P1](LEAF_P1_CROSS_CORPUS_AND_SELECTION.md).
- `T2_LORA_SHUFFLED_NULL_W1011D` (`0`): routed to [Essay II](../essays/ESSAY_II_UNLEARNING_LORA_AND_REASONING.md) and [P2](LEAF_P2_UNLEARNING_AND_CAUSAL_BLEED.md).
- `T3_UNLEARNING_DONOR_BLEED` (`0`): routed to [Essay II](../essays/ESSAY_II_UNLEARNING_LORA_AND_REASONING.md) and [P2](LEAF_P2_UNLEARNING_AND_CAUSAL_BLEED.md).
- `T6_ATLAS_SCOPE_AND_00_GAP` (`0`): routed to [Essay IV](../essays/ESSAY_IV_MUTUAL_CRITIQUE_AND_JOINT_TESTS.md) and [P1](LEAF_P1_CROSS_CORPUS_AND_SELECTION.md).
- `T7_M97_HOMONYMS_AND_GUTENBERG` (`0`): routed to [Essay IV](../essays/ESSAY_IV_MUTUAL_CRITIQUE_AND_JOINT_TESTS.md) and [P5](LEAF_P5_M97_GOVERNANCE_AND_GUTENBERG.md).

## What We Cannot Say

- `certifies_zero_unknowns: false`. Matched-budget cross-modal Ridge vs Bures–Wasserstein vs local tangent tests await `U3` and `U4`.
