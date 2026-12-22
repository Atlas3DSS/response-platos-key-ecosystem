# Essay IV: Mutual Critique & Pre-Registered Joint Tests U1-U5 (`PK-003`)

**Mirrors:** Mutual Critique & Stage-0 Prereg · **Links:** [L0](../layers/L0_elevator.md) · [PREREG](../prereg/PREREG_C2_FRAMES_KV_IMPRINTING_DELTA.json)

## Attention Strip (122 words)

Cluster C2 and Atlas collide head-on over unified coordinate frames, KV-cache transport, permanent weight imprinting, and serialized byte efficiency. C2 ships live next-token loss recovery (TransLatent 93.5%), permanent Woodbury imprinting (Vernij Table 1: 39% overall / 49.2% dark, 95% preservation), and cross-scale math edits (Ide et al. +19.2 pp), directly highlighting Atlas's unverified [00] live steering, basis-excluded 2.125 KB accounting, Wall 2 tear (0.6250->0.2812), and Wall 5 K=12 +12.62598 Qwen blow-up. Symmetrically, C2 breaks on 0.06 median neuron cosine, Wang's 94.8% model-free identity-hub confound, Bandyopadhyay's zero KV gain over 16 copied words, W10-11E RoPE+GQA failure, Ide's 2B coding loss, and W10-11G 7.59x PTQ cliffs. Five Stage-0 gates (U1-U5) govern both.

---

## 1. Symmetric Critique Summary

1. **Identity Hubs & Gauge Superposition (`NG-REC-69`).** Both *TransLatent* (`0.06` neuron cosine, `W10-11F` OOD drop `0.7563 -> 0.5726`) and Atlas's `97.1%` hub require subject-disjoint evaluation against Wang's model-free identity reference (`94.8%` shared -> `~7%` disjoint) and Ulukaya's OOD domain shift (`89% -> 48%`).
2. **KV Transport vs Short Plain Text (`NG-REC-70`).** Bandyopadhyay's `16.6–19.4x` routing speedup coexists with zero significant KV gain over `16` copied words on 4 reasoning benchmarks and `d = 2,048` lock-in; `W10-11E` breaks global Procrustes under RoPE+GQA (`rel_l2 = 1.2315`) while showing local `k = 20` rescues `rel_l2` (`0.8540`) without yet solving `top1` retrieval (`0.0833`).
3. **Permanent Imprinting vs Side-Effect Drift (`NG-REC-71`, `NG-REC-72`).** Vernij exposes BOS-less position-0 sinks and preserves `95%` general knowledge in Table 1 where Atlas `Wall 5` diverges (`K=2/3` first positive, `K=12` `+12.62598` Qwen / `+3.62951` Llama), while Ide et al.'s coding regression and cross-family rotation failure mirror `W10-11G`'s `7.59x` `Llama-3-3B` PTQ cliff.

## 2. Pre-Registered Stage-0 Joint Falsification Gates (`U1-U5`)

- **`U1` (Subject-Disjoint Hub vs Identity-Reference Null Gate — `2612.09098`, Wang, Ulukaya vs Atlas LTPH):** Fit GPA and local-tangent hubs on strictly entity-disjoint anchors; compare against model-free identity (`I`) and Gaussian references across in-domain and OOD abstract benchmarks.
  - *Falsifies target if:* Disjoint-anchor GPA fails to beat identity/Gaussian references by `>= +20 pp` or drops `> 20 pp` under Ulukaya-style OOD calibration shift.
  - *Falsifies Atlas if:* Atlas `O(M)` hub fails to beat model-free identity reference on disjoint facts or fails to narrow `W10-11F`'s `0.7563 -> 0.5726` OOD drop.
- **`U2` (RoPE-Unwrapped Unequal-Width KV vs 16-Copied-Words Gate — `2612.08683`, `knlp` vs `W10-11E`):** Run unequal-width GQA (`1024 -> 512`) RoPE-shifted KV translation on HotpotQA, MBPP-gen, HumanEval, and GSM8K against the exact `16` copied words alone.
  - *Falsifies target if:* Words-Before-KV fails anytime `Ville M_t >= 20` over `16` copied words alone or global Procrustes stays `rel_l2 >= 1.0` under RoPE shift.
  - *Falsifies Atlas if:* Local-tangent RoPE-aware KV translation fails `top1_retrieval >= 0.50` or fails to beat `16` copied words alone on live generation.
- **`U3` (Permuted-Donor & Protected-Neighbor Weight-Imprint Gate — Vernij, Ide, Palnitkar vs Atlas `Wall 5`):** Evaluate multi-layer Woodbury edits, zero-grad rotations, and Atlas simplex adapters with permuted-donor controls and held-out coding/blank-slot regressions.
  - *Falsifies target if:* Permuted-donor edits match real unseen-relation gains within `5 pp` OR math/fact imprinting degrades held-out coding `> 2.0 pp` across families.
  - *Falsifies Atlas if:* Convex simplex adapter composition (`K >= 3`) exceeds `+0.5` nats KL drift or loses `> 2.0 pp` on protected capabilities.
- **`U4` (Equal-Serialized-Byte Live Decoding Showdown — *TransLatent* vs Atlas LTPH `[00]`):** Compare total serialized bytes (core **plus** all basis/projection matrices) on identical live cross-family next-token decoding and blind `lm_head` steering.
  - *Falsifies target if:* Global *TransLatent* maps require `> 100x` full serialized bytes (incl. bases) of a multi-chart local atlas at matched live perplexity (`<= 1%` gap).
  - *Falsifies Atlas if:* Atlas LTPH fails to close `[00]` live decoding (`>= 85%` next-token gap recovery) once basis matrices are billed in full byte counts.
- **`U5` (`3.000 bpw` Quantized Multi-Donor Stability Gate — `W10-11G` vs C2 & Atlas):** Stress-test unified hubs and weight imprints under `3.000 bpw` WHT64+8-gon PTQ and 25% mid-layer FFN skipping across `Qwen3.5-4B` and `Llama-3-3B`.
  - *Falsifies target if:* Continuous GPA/Woodbury imprints degrade `> 15 pp` on `3.000 bpw` `Llama-3-3B` relative to BF16.
  - *Falsifies Atlas if:* Quantized local tangent hubs amplify `Llama-3-3B`'s `KL = 1.6602` PTQ cliff by `> 10%` or fail `<= 1.0 pp` INT4 drop on live steering.

## What We Cannot Say

- `certifies_zero_unknowns: false`. `U1-U5` remain Stage-0 (`M_0 = 1.0`) beyond sealed `W10-11E/F/G`.
