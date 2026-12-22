# 60-Second Digest (`PK-003` Cluster C2: Frames, KV & Weight Imprinting)

**Slide:** [Main Hub](../../../README.md) <- `L0` -> [L1 Slide Box](L1_c2_frames_kv_imprinting_slide_box.md)

Greenhalgh et al. (`2612.09098`), Bandyopadhyay (`2612.08683`), Vernij (*Plato's Imprint*), Ide et al. (*Weight Edits*), and five benchmarks (`Ulukaya`, `Palnitkar`, `Zheng`, `SynACK`, `Chamberlain`) extend *Plato's Key* to multi-model hubs, KV swarms, and permanent edits—colliding directly with Atlas `LTPH`/`QMB`.

Auditing `4` frozen PDFs (`124` pp.) plus `W10-11E/F/G` (`att-f5c0a4fd`) surfaces four walls:
1. **Gauge & identity hubs (`NG-REC-69`):** *TransLatent* spans `20` models (`93.5%` 5-source; `478/507` SAE features on `6` core models/`15` pairs), yet matched neurons have `0.06` median write cosine; Wang's identity hub retains `94.8%` shared (`~7%` disjoint), and Ulukaya drops `89% -> 48%` OOD.
2. **KV vs 16 words & RoPE/GQA (`NG-REC-70`):** *Universal Neuralese* speeds routing `16.6–19.4x`, yet KV adds zero significant gain over `16` copied words on 4 reasoning tasks (`d = 2,048` lock). `W10-11E` (`1024 -> 512`) breaks global Procrustes (`rel_l2 = 1.0576/1.2315`); `k = 20` local cuts `rel_l2` (`0.8351/0.8540`) while dropping shifted `top1` (`0.1667->0.0833` K, `0.0833->0` V).
3. **Imprinting & sinks (`NG-REC-71`):** Vernij exposes BOS-less sinks and hits permanent `m=100` `39%` overall / `49.2%` dark (`95%` preservation; Fig. 4 online sweep `49.2%->86.0%`); Ide's zero-grad rotation hurts 2B coding and fails cross-family.
4. **Symmetric Atlas collision (`NG-REC-72`):** Atlas's `2.125 KB` core omits bases, `Wall 2` tears `0.6250` (`N_k=128`) -> `0.2812` (`512`), `Wall 5` hits `+12.62598` Qwen (`K=12`), `W10-11F` drops `0.7563 -> 0.5726` OOD, and steering stays `[00]`.

## What We Cannot Say

`certifies_zero_unknowns: false`. Stage-0 `U1-U5` remain unexecuted beyond `W10-11E/F/G`.
