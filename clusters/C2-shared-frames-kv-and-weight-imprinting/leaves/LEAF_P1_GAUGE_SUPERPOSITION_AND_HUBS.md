# Bullion Leaf P1: Gauge Superposition & Identity Hubs (`PK-003`)

**Support Mask:** `[1, 0, 0, 0, 1, 0, 0]` (`2` Active Ridges, `5` Punched Holes) · **Source:** [RIDGE_HOLE_SUPPORT_MASK.json](RIDGE_HOLE_SUPPORT_MASK.json)

## Active Ridges

### Ridge `T1_GAUGE_SUPERPOSITION_AND_IDENTITY_HUB`
Greenhalgh et al. (`2612.09098`) align `20` models (`135M–72B`, `89.9%` single-source, `93.5%` 5-source) sharing `478/507` SAE features across the `6` core models (`15` pairs, `r >= 0.7`), yet matched individual neurons yield **`0.06` median** write cosine across identical-architecture seeds (Gower 1975 orthogonal gauge freedom, p. `9`). Claire Wang (*Sciscape*) shows model-free identity references retain `94.8%` on shared facts (`~7%` disjoint), while Ulukaya (`54` runs) drops `89% -> 48%` nDCG@10 OOD (`100`-doc SVD collapse, `NG-REC-69`).

### Ridge `T5_W1011F_GPA_OOD_AND_HOLONOMY`
Sealed live-silicon `W10-11F` (`att-f5c0a4fd`, `k = 32`, `4` models) measures 3-cycle holonomy `H_3 = 0.0700..0.0855` where 2-hop factual GPA matches direct (`0.7563` held-out cosine), yet OOD abstract GPA drops sharply to `0.5726` (`6.25%` chance top-1 on `3/4` cycles), confirming shared-frame hubs degrade off-manifold (`NG-REC-69`).

## Punched Holes

- `T2_KV_16WORD_NULL_AND_ROPE_W1011E` (`0`): routed to [Essay II](../essays/ESSAY_II_UNIVERSAL_NEURALESE_KV_AND_ROPE.md) and [P2](LEAF_P2_KV_ROPE_GQA_AND_WORDS_NULL.md).
- `T3_SINKS_WOODBURY_AND_IDE_ROTATION` (`0`): routed to [Essay III](../essays/ESSAY_III_WEIGHT_IMPRINTING_AND_ATLAS_COLLISION.md) and [P3](LEAF_P3_IMPRINTING_AND_SINKS.md).
- `T4_ATLAS_BASES_WALL2_WALL5` (`0`): routed to [Essay III](../essays/ESSAY_III_WEIGHT_IMPRINTING_AND_ATLAS_COLLISION.md) and [P3](LEAF_P3_IMPRINTING_AND_SINKS.md).
- `T6_W1011G_PTQ_KNEES_AND_KAGGLE_PVF` (`0`): routed to [Essay III](../essays/ESSAY_III_WEIGHT_IMPRINTING_AND_ATLAS_COLLISION.md) and [P4](LEAF_P4_SILICON_W1011EFG_AND_KAGGLE_PVF.md).
- `T7_M97_ANCESTORS_AND_GUTENBERG` (`0`): routed to [Essay IV](../essays/ESSAY_IV_MUTUAL_CRITIQUE_AND_JOINT_TESTS.md) and [P5](LEAF_P5_M97_GOVERNANCE_AND_GUTENBERG.md).

## What We Cannot Say

- `certifies_zero_unknowns: false`. Disjoint-anchor GPA vs model-free identity and local-chart hubs awaits `U1`.
