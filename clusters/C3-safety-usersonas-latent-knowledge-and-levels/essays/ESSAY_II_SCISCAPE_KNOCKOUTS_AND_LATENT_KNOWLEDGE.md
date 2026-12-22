# Essay II: Sciscape Noise Knockouts, Outlier Channels & Latent Attribution (`PK-004`)

**Mirrors:** Claire Wang (21 *Sciscape* Reports) & Shen et al. (`2612.17246`) · **Links:** [L0](../layers/L0_elevator.md) · [L5 Proofs](../layers/L5_primary_proofs.md)

## Attention Strip (100 words)

Claire Wang's 21-report Sciscape diagnostic series and Shen et al.'s 83-page Latent Knowledge Survey (arXiv:2612.17246) deliver the sharpest methodological audit of the entire Plato's Key ecosystem—and strike Atlas's own public hubs with equal force. On 0.5-1B Qwen models, Wang shows norm-matched random noise recovers roughly three-quarters as many dark memories as donor states, recipient mean-key writing recovers 9.3% (knockout ratio 1.34), shared-fact hubs pass with a model-free identity reference, and Gemma-3-1B outlier coordinates carry 48%-98% of key squared norm, halving calibrated CKA. Both Hazy Research and Atlas must clear these null controls.

---

## 1. Credit & The Elicitation-vs-New-Learning Problem (`2612.17246`, Wang)

We warmly credit **Shen et al. (`2612.17246`, `83` pp.)** for placing *Plato's Key*'s dark memories inside a broader taxonomy of parametric, implicit, and dark latent knowledge—highlighting the central attribution question of whether activation patching injects genuinely new donor knowledge or merely nudges latent recipient circuits over a decoding threshold—and **Claire Wang** for running `21` relentless empirical knockouts on *Sciscape*.

## 2. Four Sciscape Knockouts That Hit Both Ecosystems (`NG-REC-74`)

1. **Norm-Matched Noise & Mean-Key Knockouts:** On `0.5–1B` Qwen models, injecting **norm-matched random noise** recovers **`~3/4`** as many dark memories as donor states, and writing the recipient's own **mean key** recovers **`9.3%`** (`knockout ratio 1.34`). By exact set-difference algebra (`count(D) - count(N) = count(D minus N) - count(N minus D)`, `L4 Specimen A2`), raw recovery counts cannot certify donor-specific transfer without paired per-item shuffled-donor controls (converging with `PK-001`'s `-2.69 pp` clean `unseen_answer_dark` gap!).
2. **Model-Free Identity-Reference Hubs:** As formalized in `PK-003 L5 Proof A`, shared-fact hubs reduce to `(X^T I)(I^T Y) = X^T Y`, retaining **`94.8%`** with an identity matrix containing **NO model** before collapsing to `~7%` on disjoint facts.
3. **Outlier-Coordinate Squared-Norm Dominance:** In `Gemma-3-1B`, a tiny set of outlier coordinates carries **`48%–98%` of key squared norm**, cutting calibrated CKA in half—paralleling Hotelling (1936) whitening and directly challenging Atlas's unwhitened local SVD (`Wall 2` rank-4 tear `0.6250 @ N_k=128 -> 0.2812 @ 512`).
4. **Symmetric Bite on Atlas:** Atlas's `local-tangent-procrustes-hub` (`141/144` INT4 author teleportation, `97.1%` hub) has NOT yet been audited against Wang's identity-reference hub null, norm-matched noise floor, or outlier-coordinate clipping (`U1`), and Atlas `Study 1339` (`82.4%` probe tax) empirically confirms Shen et al.'s elicitation-cost warning (`U5`). Notice also that `2612.17246`'s two `Fisher` hits refer to Matena & Raffel's Fisher-weighted model averaging—leaving Fisher (1922) statistical sufficiency uncited.

## What We Cannot Say

- `certifies_zero_unknowns: false`. Paired donor-exclusive noise/mean-key/outlier-clipping controls across both large (`>= 7B`) *Plato's Key* pairs and Atlas LTPH remain Stage-0 (`U1`).
