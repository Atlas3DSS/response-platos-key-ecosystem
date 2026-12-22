# Essay II: Universal Neuralese KV Swarms, The 16-Word Null & W10-11E RoPE/GQA Breaks (`PK-003`)

**Mirrors:** Bandyopadhyay (`2612.08683`), Chamberlain (`knlp`) & `W10-11E` · **Links:** [L0](../layers/L0_elevator.md) · [L5 Proofs](../layers/L5_primary_proofs.md)

## Attention Strip (106 words)

Bandyopadhyay (arXiv:2612.08683, Universal Neuralese) aligns three sender families via per-layer Procrustes into a trained KV translator for Qwen2.5-1.5B, achieving 16.6-19.4x speedups over 128-token English on 8-way routing (93.39% vs 94%) and beating Eng-128 on stripped MBPP-8 via Words-Before-KV (85.60% vs 77.04%). Yet his own decisive control exposes a hard ceiling: KV states add zero statistically significant gain over the 16 copied words alone on HotpotQA, MBPP generation, HumanEval, or GSM8K, all three senders share identical width d=2,048, and our live W10-11E run breaks global Procrustes under RoPE+GQA mismatch (1024 to 512, rel_l2 = 1.2315).

---

## 1. Credit & The Decisive 16-Copied-Words Control (`NG-REC-70`)

We credit **Bandyopadhyay (`2612.08683`, `18` pp.)** both for demonstrating real `16.6–19.4x` routing acceleration (`93.39%` vs `94%` Eng-128; `+13.11 pp` over copied words on `717` untouched routing problems) AND for candidly reporting the exact Fisher (1922) sufficiency ablation that bounds Words-Before-KV:
- Comparing `16 copied words + scaled KV` against **`16 copied words alone`** reveals **ZERO statistically significant gain from KV transport** on **HotpotQA**, **MBPP generation**, **HumanEval**, or **GSM8K**!
- Moreover, all three aligned sender families share the exact same width **`d = 2,048`**, and the paper omits rotary-position (`RoPE`) shift ablations across mismatched grouped-query attention (`GQA`) head layouts.

## 2. Sealed Live-Silicon `W10-11E`: Global Procrustes Fails RoPE+GQA (`1024 -> 512`)

Testing `2612.08683` and `Chamberlain`'s `knlp` KV translation directly across mismatched GQA KV widths (`donor = 1,024 -> recipient = 512`) on `Tesla V100-PCIE-32GB` (`w10_11_E.json`, `att-f5c0a4fd`, `L5 Proof B`) exposes two symmetric truths:
- **Global Procrustes FAILS:** Even at matched token positions, global `K` `rel_l2 = 1.0576` (`cos = 0.6204`), worsening under RoPE position shift to **`rel_l2 = 1.2315`** (`cos = 0.5218`; `V` `rel_l2 = 1.2065 / 1.2100`).
- **Local Tangent `k = 20` Partially Rescues — With an Honest `S=0` Caveat:** Local `k = 20` cuts `K` `rel_l2` by `21%–31%` to **`0.8351`** (same-pos, `cos = 0.6943`) and **`0.8540`** (RoPE-shifted, `cos = 0.6751`), and rescues `V` `rel_l2` to `0.9683 / 0.9582`. Yet `top1_retrieval` under RoPE shift stays low (`0.0833` on `K`, `0.0000` on `V` vs `0.1667`/`0.0833` global) — proving that cosine/`rel_l2` improvement still requires RoPE-aware phase unwrapping before live unequal-width KV swarms beat `16` plain-text words (`U2`)!

## What We Cannot Say

- `certifies_zero_unknowns: false`. Live decoding accuracy of RoPE-unwrapped unequal-width KV swarms over `16`-word text baselines remains unmeasured until `U2` executes.
