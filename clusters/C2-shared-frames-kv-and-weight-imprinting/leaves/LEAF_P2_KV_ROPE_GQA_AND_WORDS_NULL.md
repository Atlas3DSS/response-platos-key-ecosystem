# Bullion Leaf P2: KV Swarms, RoPE/GQA & Atlas Boundaries (`PK-003`)

**Support Mask:** `[0, 1, 0, 1, 0, 0, 0]` (`2` Active Ridges, `5` Punched Holes) · **Source:** [RIDGE_HOLE_SUPPORT_MASK.json](RIDGE_HOLE_SUPPORT_MASK.json)

## Active Ridges

### Ridge `T2_KV_16WORD_NULL_AND_ROPE_W1011E`
Bandyopadhyay (`2612.08683`) accelerates 8-way routing `16.6–19.4x` (`93.39%` vs `94%`) and beats Eng-128 on stripped MBPP-8 (`85.60%` vs `77.04%`), yet KV adds zero statistically significant lift over `16` copied words alone on HotpotQA, MBPP generation, HumanEval, or GSM8K and requires equal `d = 2,048` senders. On sealed `W10-11E` (RoPE+GQA `1024 -> 512`), global Procrustes fails (`same_pos K rel_l2 = 1.0576`, `rope_shifted 1.2315`), while local `k = 20` rescues `rel_l2` (`0.8351/0.8540`, `cos 0.6943/0.6751`) while dropping shifted `top1` (`0.1667 -> 0.0833` K, `0.0833 -> 0.0000` V, `NG-REC-70`).

### Ridge `T4_ATLAS_BASES_WALL2_WALL5`
Symmetrically, Atlas `local-tangent-procrustes-hub` excludes basis matrices from its `2.125 KB` INT4 core, leaves live cross-family logit steering `[00]` (`0/12` `lm_head`, `0/4` collars), records `Wall 2` rank-4 tear `0.6250` (`N_k = 128`) -> `0.2812` (`N_k = 512`), and hits `Wall 5` first positive at `Qwen K=2 (+0.07489)` / `Llama K=3 (+0.07265)`, reaching `K=12` `+12.62598 nats` (`Qwen`, `erank 11.807`) vs `+3.62951` (`Llama`, `erank 11.927`, `NG-REC-72`).

## Punched Holes

- `T1_GAUGE_SUPERPOSITION_AND_IDENTITY_HUB` (`0`): routed to [Essay I](../essays/ESSAY_I_TRANSLATENT_GAUGE_AND_IDENTITY_HUBS.md) and [P1](LEAF_P1_GAUGE_SUPERPOSITION_AND_HUBS.md).
- `T3_SINKS_WOODBURY_AND_IDE_ROTATION` (`0`): routed to [Essay III](../essays/ESSAY_III_WEIGHT_IMPRINTING_AND_ATLAS_COLLISION.md) and [P3](LEAF_P3_IMPRINTING_AND_SINKS.md).
- `T5_W1011F_GPA_OOD_AND_HOLONOMY` (`0`): routed to [Essay I](../essays/ESSAY_I_TRANSLATENT_GAUGE_AND_IDENTITY_HUBS.md) and [P1](LEAF_P1_GAUGE_SUPERPOSITION_AND_HUBS.md).
- `T6_W1011G_PTQ_KNEES_AND_KAGGLE_PVF` (`0`): routed to [Essay III](../essays/ESSAY_III_WEIGHT_IMPRINTING_AND_ATLAS_COLLISION.md) and [P4](LEAF_P4_SILICON_W1011EFG_AND_KAGGLE_PVF.md).
- `T7_M97_ANCESTORS_AND_GUTENBERG` (`0`): routed to [Essay IV](../essays/ESSAY_IV_MUTUAL_CRITIQUE_AND_JOINT_TESTS.md) and [P5](LEAF_P5_M97_GOVERNANCE_AND_GUTENBERG.md).

## What We Cannot Say

- `certifies_zero_unknowns: false`. RoPE-unwrapped live unequal-width KV decoding over `16`-word text nulls awaits `U2`.
