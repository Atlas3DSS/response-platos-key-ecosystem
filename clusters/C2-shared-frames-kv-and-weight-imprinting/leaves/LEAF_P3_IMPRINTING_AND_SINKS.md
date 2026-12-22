# Bullion Leaf P3: Weight Imprinting, Sinks & Wall 5 (`PK-003`)

**Support Mask:** `[0, 0, 1, 1, 0, 0, 0]` (`2` Active Ridges, `5` Punched Holes) · **Source:** [RIDGE_HOLE_SUPPORT_MASK.json](RIDGE_HOLE_SUPPORT_MASK.json)

## Active Ridges

### Ridge `T3_SINKS_WOODBURY_AND_IDE_ROTATION`
Vernij (*Plato's Imprint*) diagnoses multi-layer readout, subject-prefix leakage, and BOS-less position-0 rank-1 attention sinks: permanent Table 1 `m=100` `Mistral->Qwen-7B` Woodbury edits achieve `39%` overall, `49.2%` dark, `20%` absent (`10%` shuffled, `95%` preservation), while Fig. 4 `49.2% -> 86.0%` / `15.7% -> 29.7%` is an online trajectory scale sweep (not donor-off). Ide et al. port Qwen3.5-0.8B math fixes zero-grad to 2B (`MATH-500` `67.7% -> 86.9%`) and 27B (`34x`), yet zero-grad rotation hurts 2B coding and fails cross-family, forcing a 30-step gradient next-token-diff fallback (`61.0% -> 68.6%`, `8.4 pp` below 7B RL, `NG-REC-71`).

### Ridge `T4_ATLAS_BASES_WALL2_WALL5`
Vernij's multi-layer stability (`95%` preservation) contrasts with Atlas `quotient-manifold-bridges@9f0de88b179d` `Wall 5` (first positive `Qwen K=2 +0.07489`, `Llama K=3 +0.07265`; `K=12` `+12.62598` Qwen `erank 11.807` vs `+3.62951` Llama `erank 11.927`), `Wall 2` rank-4 tear (`0.6250 @ N_k=128 -> 0.2812 @ N_k=512`), basis-excluded `2.125 KB` byte claims, and unverified `[00]` live steering (`NG-REC-72`).

## Punched Holes

- `T1_GAUGE_SUPERPOSITION_AND_IDENTITY_HUB` (`0`): routed to [Essay I](../essays/ESSAY_I_TRANSLATENT_GAUGE_AND_IDENTITY_HUBS.md) and [P1](LEAF_P1_GAUGE_SUPERPOSITION_AND_HUBS.md).
- `T2_KV_16WORD_NULL_AND_ROPE_W1011E` (`0`): routed to [Essay II](../essays/ESSAY_II_UNIVERSAL_NEURALESE_KV_AND_ROPE.md) and [P2](LEAF_P2_KV_ROPE_GQA_AND_WORDS_NULL.md).
- `T5_W1011F_GPA_OOD_AND_HOLONOMY` (`0`): routed to [Essay I](../essays/ESSAY_I_TRANSLATENT_GAUGE_AND_IDENTITY_HUBS.md) and [P1](LEAF_P1_GAUGE_SUPERPOSITION_AND_HUBS.md).
- `T6_W1011G_PTQ_KNEES_AND_KAGGLE_PVF` (`0`): routed to [Essay III](../essays/ESSAY_III_WEIGHT_IMPRINTING_AND_ATLAS_COLLISION.md) and [P4](LEAF_P4_SILICON_W1011EFG_AND_KAGGLE_PVF.md).
- `T7_M97_ANCESTORS_AND_GUTENBERG` (`0`): routed to [Essay IV](../essays/ESSAY_IV_MUTUAL_CRITIQUE_AND_JOINT_TESTS.md) and [P5](LEAF_P5_M97_GOVERNANCE_AND_GUTENBERG.md).

## What We Cannot Say

- `certifies_zero_unknowns: false`. Permuted-donor and protected-neighbor coding regressions on Woodbury edits and simplex adapters await `U3`.
