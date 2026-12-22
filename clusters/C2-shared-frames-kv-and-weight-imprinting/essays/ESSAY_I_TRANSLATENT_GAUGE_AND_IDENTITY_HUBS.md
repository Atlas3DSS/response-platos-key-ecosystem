# Essay I: TransLatent Gauge Superposition, Identity Hubs & Calibration Shift (`PK-003`)

**Mirrors:** Greenhalgh et al. (`2612.09098`), Wang (*Sciscape*), Ulukaya, SynACK & Zheng · **Links:** [L0](../layers/L0_elevator.md) · [L5 Proofs](../layers/L5_primary_proofs.md)

## Attention Strip (100 words)

Greenhalgh et al. (arXiv:2612.09098, TransLatent) scale Gower's (1975) Generalized Procrustes Analysis to 20 models across 10 families (135M to 72B, widths 576 to 8,192), recovering 89.9% of the next-token loss gap from one source and 93.5% from five pooled sources. Yet their own neuron audit (478/507 shared SAE features alongside 0.06 median matched-neuron write cosine), Claire Wang's model-free identity-reference confound (94.8% shared, collapsing to ~7% disjoint), Ulukaya's 89%-to-48% OOD calibration drop, and our W10-11F GPA OOD drop (0.7563 to 0.5726) jointly expose why shared-fact hubs cannot certify universal coordinates.

---

## 1. Credit & Scale: *TransLatent* (`2612.09098`) vs Atlas's Hub

We warmly credit **Greenhalgh et al. (`2612.09098`, `40` pp.)** for scaling unified coordinate-frame alignment to `20` models across `10` families (`135M–72B`, hidden widths `576–8,192`) and measuring live next-token loss recovery directly (`89.9%` single-source vs mean-state baseline, `93.5%` 5-source pooling beating `92.4%` direct linear stitching). Unlike Atlas's `local-tangent-procrustes-hub`—which achieved `97.92%` (`141/144`) offline author retrieval while passing `0/12` blind `lm_head` injection and leaving live cross-family logit steering `[00]`—*TransLatent* delivers working multi-donor next-token decoding.

## 2. Gauge-Rotated Superposition & The Identity-Reference Confound (`NG-REC-69`)

Three converging pieces of evidence bound what shared-frame hubs actually prove:
1. **Gower (1975) Gauge Freedom Inside *TransLatent*:** `478/507` SAE features align across the `6` core models (`15` pairs, `r >= 0.7`, pp. `1–2`), yet matched individual neurons have **median** write-direction cosine **`0.06`** even across identical-architecture random seeds (p. `9`)! That parallels Gower's orthogonal gauge invariance (`L5 Proof A`): representations share rotated subspaces, not canonical neuron axes (echoed by `SynACK`'s 256-D GPA rejecting Jungian archetype privilege and Atlas `Wall 2`'s rank-4 SVD tear `0.6250` at `N_k=128` -> `0.2812` at `N_k=512`).
2. **Claire Wang's Identity-Hub Confound (*Sciscape*):** Projecting overlapping facts onto an identity frame leaves cross-covariance `(X^T I)(I^T Y) = X^T Y` intact, and empirically Wang's **empty identity reference with NO model inside** retains **`94.8%`** on shared facts before collapsing to **`~7%`** on disjoint facts (where true consensus retains `92.7%`)! This hits *TransLatent* GPA AND Atlas's `97.1%` hub symmetrically (`U1`).
3. **Calibration Domain Shift & OOD Collapse (`Ulukaya`, `W10-11F`):** Ulukaya's `54` runs drop from **`89%`** SciFact nDCG@10 (`900` own-index docs) to **`48%`** (`4,500` out-of-domain news docs) with a `100`-doc SVD conditioning breakdown. Independently, our sealed **`W10-11F`** 4-model GPA run (`att-f5c0a4fd`, `H_3 = 0.0700..0.0855`) holds `0.7563` held-out factual cosine yet drops to **`0.5726`** on OOD abstract (`6.25%` chance top-1 on `3/4` cycles!).

## What We Cannot Say

- `certifies_zero_unknowns: false`. Subject-disjoint GPA vs identity-reference and local-chart comparisons at matched calibration budgets await `U1`.
