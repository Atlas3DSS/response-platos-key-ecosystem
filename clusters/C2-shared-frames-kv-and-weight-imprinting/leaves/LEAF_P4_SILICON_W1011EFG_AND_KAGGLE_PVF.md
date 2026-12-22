# Bullion Leaf P4: Live W10-11E/G Silicon & Kaggle PVF (`PK-003`)

**Support Mask:** `[0, 1, 0, 0, 0, 1, 0]` (`2` Active Ridges, `5` Punched Holes) · **Source:** [RIDGE_HOLE_SUPPORT_MASK.json](RIDGE_HOLE_SUPPORT_MASK.json)

## Active Ridges

### Ridge `T2_KV_16WORD_NULL_AND_ROPE_W1011E`
Sealed `W10-11E` (`att-f5c0a4fd`) pins exact RoPE+GQA `1024 -> 512` ratios: global `K` `rel_l2` climbs `1.0576 -> 1.2315` (`+16.44%`), local `k = 20` cuts `rel_l2` `-21.04%` same-pos (`0.8351`) and `-30.65%` RoPE-shifted (`0.8540`), while `top1` stays `0.0833`. Kaggle `T14` Specimen B (`L4`) tests KV lift over `16` copied words via `M_8 = (3/2)^8 = 25.6289 > 20` (`NG-REC-70`).

### Ridge `T6_W1011G_PTQ_KNEES_AND_KAGGLE_PVF`
Sealed `W10-11G` (`3.000 bpw` WHT64+8-gon PTQ + 25% FFN-skip knees) reveals massive architecture asymmetry: `Qwen3.5-4B` holds `KL = 0.2187` (mid-skip `+0.6006` vs early `+5.0296` = `8.37x` safer), whereas `DeepHermes-3-Llama-3-3B-Preview` hits `PPL 48.77 -> 266.06` (`KL = 1.6602` = `7.59x` worse!), bounding smooth continuous-frame portability on quantized silicon (`U5`).

## Punched Holes

- `T1_GAUGE_SUPERPOSITION_AND_IDENTITY_HUB` (`0`): routed to [Essay I](../essays/ESSAY_I_TRANSLATENT_GAUGE_AND_IDENTITY_HUBS.md) and [P1](LEAF_P1_GAUGE_SUPERPOSITION_AND_HUBS.md).
- `T3_SINKS_WOODBURY_AND_IDE_ROTATION` (`0`): routed to [Essay III](../essays/ESSAY_III_WEIGHT_IMPRINTING_AND_ATLAS_COLLISION.md) and [P3](LEAF_P3_IMPRINTING_AND_SINKS.md).
- `T4_ATLAS_BASES_WALL2_WALL5` (`0`): routed to [Essay III](../essays/ESSAY_III_WEIGHT_IMPRINTING_AND_ATLAS_COLLISION.md) and [P3](LEAF_P3_IMPRINTING_AND_SINKS.md).
- `T5_W1011F_GPA_OOD_AND_HOLONOMY` (`0`): routed to [Essay I](../essays/ESSAY_I_TRANSLATENT_GAUGE_AND_IDENTITY_HUBS.md) and [P1](LEAF_P1_GAUGE_SUPERPOSITION_AND_HUBS.md).
- `T7_M97_ANCESTORS_AND_GUTENBERG` (`0`): routed to [Essay IV](../essays/ESSAY_IV_MUTUAL_CRITIQUE_AND_JOINT_TESTS.md) and [P5](LEAF_P5_M97_GOVERNANCE_AND_GUTENBERG.md).

## What We Cannot Say

- `certifies_zero_unknowns: false`. `3.000 bpw` multi-donor decoding benchmarks await `U5`.
