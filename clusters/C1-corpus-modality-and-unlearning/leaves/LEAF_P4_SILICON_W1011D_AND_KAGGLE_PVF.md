# Bullion Leaf P4: Live W10-11D Silicon & Kaggle PVF (`PK-002`)

**Support Mask:** `[0, 1, 0, 1, 0, 0, 0]` (`2` Active Ridges, `5` Punched Holes) · **Source:** [RIDGE_HOLE_SUPPORT_MASK.json](RIDGE_HOLE_SUPPORT_MASK.json)

## Active Ridges

### Ridge `T2_LORA_SHUFFLED_NULL_W1011D`
Kaggle `T13` Specimen A2 (`L4`) verifies `W10-11D` (`att-f5c0a4fd`) exact NLL arithmetic: unpatched `5.5416`, `pre_teach_patch = 6.6249`, `taught_patch = 6.2523`, `shuffled_null = 6.2120` — proving how omitting shuffled-donor controls flips a `+0.0403` loss into an illusory `-0.3726` gain (`NG-REC-66`).

### Ridge `T4_REASONING_QWEN3_AND_SIGNTEST`
Kaggle `T13` Specimen A1 (`L4`) proves marginal `23/59 -> 25/59` (`39.0% -> 42.4%`) on `2612.22508` gives exact paired two-sided sign-test `p >= 2 * (1/2)^2 = 0.5000` (`0.5000` best-case `n_- = 0`), leaving visual-shift gains unresolved alongside `Llama-3.1-8B-Inst`'s test-set sweep and `Qwen3-8B`'s `1.7%` text collapse (`NG-REC-66`).

## Punched Holes

- `T1_CROSS_CORPUS_SCREENING` (`0`): routed to [Essay I](../essays/ESSAY_I_CROSS_CORPUS_AND_PRE_RLHF.md) and [P1](LEAF_P1_CROSS_CORPUS_AND_SELECTION.md).
- `T3_UNLEARNING_DONOR_BLEED` (`0`): routed to [Essay II](../essays/ESSAY_II_UNLEARNING_LORA_AND_REASONING.md) and [P2](LEAF_P2_UNLEARNING_AND_CAUSAL_BLEED.md).
- `T5_AUDIO_RIDGE_AND_SSM_MARGINS` (`0`): routed to [Essay III](../essays/ESSAY_III_CROSS_MODAL_AND_SSM_MARGINS.md) and [P3](LEAF_P3_REASONING_LORA_AND_MODALITY.md).
- `T6_ATLAS_SCOPE_AND_00_GAP` (`0`): routed to [Essay IV](../essays/ESSAY_IV_MUTUAL_CRITIQUE_AND_JOINT_TESTS.md) and [P1](LEAF_P1_CROSS_CORPUS_AND_SELECTION.md).
- `T7_M97_HOMONYMS_AND_GUTENBERG` (`0`): routed to [Essay IV](../essays/ESSAY_IV_MUTUAL_CRITIQUE_AND_JOINT_TESTS.md) and [P5](LEAF_P5_M97_GOVERNANCE_AND_GUTENBERG.md).

## What We Cannot Say

- `certifies_zero_unknowns: false`. `N >= 200` unseen-image visual tests and reasoning-model rescues remain Stage-0 (`U3`, `U4`).
