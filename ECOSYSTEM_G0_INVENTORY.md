# Stage-0 G0 Inventory, Live-Silicon Pins & Monotonic Nogood Ledger (`NG-REC-01..76`)

**Navigation:** [Main Hub](README.md) · [Machine-Readable JSON](ECOSYSTEM_G0_INVENTORY.json) · [M97 Ancestors](M97_ANCESTOR_DERIVATIONS.md) · [Reverse Graph](REVERSE_GRAPH.json)

- **Pinned Upstream Flagship:** [https://github.com/HazyResearch/platos-key](https://github.com/HazyResearch/platos-key) at commit `1e22acb7b2e479e8d43e88e0371dfec0f03f598f` (authors: Vivien Cheng, Jerry Liu, Stuart H. Sul, Yasa Baig, Morris Yau, Christopher Ré, Stanford Hazy Research, Dec 21 2026; companion blog `981,528` bytes, `sha256=ed4815548c5431bf`).
- **Frozen Primary PDFs:** `16/16` open PDFs (`1` flagship + `12` arXiv follow-ups + `3` technical whitepapers; **`545`** total pages, `44,543,503` bytes). Zero third-party PDFs are redistributed in this public repository; SHA-256 digests pin exact Stage-0 copies in our private audit vault.
- **Probed Ecosystem URLs (`116` total from `UPSTREAM_README.md` + `UPSTREAM_ARCHIVE.md`):** `105` `G0_VERIFIED_OPEN_WEB`, `2` `G0_VERIFIED_OPEN_PDF` (note Ide's `weight-edits.pdf` URL probe truncated at the `2,000,000`-byte prefix `e84087d8` with `truncated: true`, while the complete `3,772,886`-byte PDF `3c04beed` is frozen in `frozen_primary_pdfs`!), `1` `OPEN_HTML_NOT_DIRECT_PDF` (GitHub HTML wrapper for Reid's `Symposion` PDF, frozen via raw GitHub URL), **`7` `DEFERRED_BOT_GATE_HTML_CHALLENGE`**, and **`1` `DEFERRED_BOT_GATE_HTTP_403`** (`8` total bot/WAF gates, **`0`** bypass attempts).

## 1. Frozen `16`-PDF Stage-0 Registry (`545` Pages Total)

| PDF Slug | Audit Unit | Pages | Bytes | SHA-256 (16-hex) | G0 Status |
|---|---|---:|---:|---|---|
| `arxiv_2612.01594` | `PK-002` | `24` | `2,580,920` | `692ed88b57b5fbea` | `G0_VERIFIED_OPEN_PDF` |
| `arxiv_2612.02712` | `PK-002` | `59` | `9,616,100` | `e3771b45a35d723c` | `G0_VERIFIED_OPEN_PDF` |
| `arxiv_2612.06379` | `PK-004` | `28` | `1,290,684` | `3440d823363e196c` | `G0_VERIFIED_OPEN_PDF` |
| `arxiv_2612.08683` | `PK-003` | `18` | `490,786` | `ede920cf15c967ff` | `G0_VERIFIED_OPEN_PDF` |
| `arxiv_2612.09098` | `PK-003` | `40` | `1,014,796` | `05fe032a18a8f00f` | `G0_VERIFIED_OPEN_PDF` |
| `arxiv_2612.11053` | `PK-004` | `12` | `749,750` | `9281a9ebf455e41e` | `G0_VERIFIED_OPEN_PDF` |
| `arxiv_2612.12233` | `PK-002` | `17` | `319,370` | `a0550a3941966e8a` | `G0_VERIFIED_OPEN_PDF` |
| `arxiv_2612.15723` | `PK-002` | `23` | `863,412` | `c145cf16e791d4fb` | `G0_VERIFIED_OPEN_PDF` |
| `arxiv_2612.17246` | `PK-004` | `83` | `15,584,880` | `de43159d128362a3` | `G0_VERIFIED_OPEN_PDF` |
| `arxiv_2612.18595` | `PK-002` | `5` | `928,378` | `3a64c70b325adc60` | `G0_VERIFIED_OPEN_PDF` |
| `arxiv_2612.22508` | `PK-002` | `5` | `659,330` | `ee4804ce02fe0bf8` | `G0_VERIFIED_OPEN_PDF` |
| `arxiv_2612.29034` | `PK-004` | `126` | `4,703,088` | `bb5f3ebdccb97d49` | `G0_VERIFIED_OPEN_PDF` |
| `code_vernij_platos_imprint_pdf` | `PK-003` | `6` | `314,162` | `e776bee3f59e4abe` | `G0_VERIFIED_OPEN_PDF` |
| `flagship_platos_key` | `PK-001` | `22` | `1,031,417` | `2b221c4f5ed39289` | `G0_VERIFIED_OPEN_PDF` |
| `writeup_ide_weight_edits_pdf` | `PK-003` | `60` | `3,772,886` | `3c04beedcdf88671` | `G0_VERIFIED_OPEN_PDF` |
| `writeup_reid_symposion_pdf` | `PK-002` | `17` | `623,544` | `c553d7f1eee8b463` | `G0_VERIFIED_OPEN_PDF` |

## 2. Transparent Non-Open, Bot-Gated & Truncated Probe Log (`8` `DEFERRED_BOT_GATE`, `1` HTML Wrapper, `1` Truncated Probe, `0` Bypass Attempts)

| # | Category | G0 Status | HTTP | URL & Probe Note |
|---:|---|---|---:|---|
| `6` | `code_demos` | `DEFERRED_BOT_GATE_HTTP_403` | `403` | `https://rizumita.medium.com/zero-regression-kv-hot-patching-and-zero-shot-cross-model-control-transfer-kestrom-kv-and-kestrom-e4dc84e35cbc` |
| `8` | `code_demos` | `DEFERRED_BOT_GATE_HTML_CHALLENGE` | `200` | `https://pypi.org/project/plato-maps/` |
| `12` | `code_demos` | `DEFERRED_BOT_GATE_HTML_CHALLENGE` | `200` | `https://x.com/kataletheia/status/2128562102990467444` |
| `18` | `code_demos` | `DEFERRED_BOT_GATE_HTML_CHALLENGE` | `200` | `https://pypi.org/project/kvhawk/2.4.7/` |
| `19` | `code_demos` | `DEFERRED_BOT_GATE_HTML_CHALLENGE` | `200` | `https://x.com/Orwelian84/status/2133265520032203137` |
| `20` | `code_demos` | `DEFERRED_BOT_GATE_HTML_CHALLENGE` | `200` | `https://x.com/TensorSlay/status/2127049783697408457` |
| `21` | `code_demos` | `DEFERRED_BOT_GATE_HTML_CHALLENGE` | `200` | `https://x.com/chang_trenton/status/2129786926999986399` |
| `1` | `experiments_writeups` | `OPEN_HTML_NOT_DIRECT_PDF` | `200` | `https://github.com/conorreid/symposion/blob/main/paper/main.pdf` |
| `4` | `experiments_writeups` | `G0_VERIFIED_OPEN_PDF` | `200` | `https://kohsukeide.github.io/blog/posts/weight-edit-files/assets/weight-edits.pdf` (`truncated=true`, `2MB` probe prefix vs `3,772,886B` frozen PDF `3c04beed`) |
| `20` | `experiments_writeups` | `DEFERRED_BOT_GATE_HTML_CHALLENGE` | `200` | `https://x.com/JoshuaD10051246/status/2128268019478757602` |

*(All `116` probed ecosystem URLs—including `truncated` booleans, all `105` open web links, and `2` open PDFs—are serialized in full inside [ECOSYSTEM_G0_INVENTORY.json](ECOSYSTEM_G0_INVENTORY.json).)*

## 3. Sealed Live-Silicon Cross-References (`Tesla V100-PCIE-32GB`, `att-f5c0a4fd`)

| Run ID | Unit | JSON SHA-256 (16-hex) | Verified Live-Silicon Result (Symmetric `S=0`) |
|---|---|---|---|
| `W10-11C` | `PK-004` | `385b3ef072f56800` | 3 models (Llama-3-3B, Qwen2.5-7B, Qwen3.5-4B) -> 6 directed pairs: near-zero zero-shot refusal cosines across all 6/6 pairs (-0.0123..+0.0095 global; +0.0057..+0.0772 local k=24; no binary refusal threshold recorded); local k=24 beats global 6/6 on both mean cosine and rel_l2 for factual (cos 0.6778..0.7752 vs 0.5928..0.7101, rel_l2 delta -0.2952..-0.1605) and OOD abstract (rel_l2 delta -0.5574..-0.2376), with top1 W/T/L 1/5/0 factual & 3/2/1 OOD, while ridge_lam20 (0.6959) edges k=24 (0.6913) on Llama-3-3B->Qwen2.5-7B. |
| `W10-11D` | `PK-002` | `87b51dca131e665e` | Qwen3.5-0.8B -> frozen DeepHermes-3-Llama-3-3B-Preview: mid-layer directional invariance cos=1.0000 at shift rel_l2=1.4587 (note donor_after_shallow_unlearn_nll remained 0.0, so no demonstrated donor forgetting), while cross-family Schindler extension trails shuffled null (taught NLL 6.2523 vs shuffled 6.2120 = +0.0403 worse; unpatched 5.5416, pre_teach 6.6249). |
| `W10-11E` | `PK-003` | `1f56d70cacea0f02` | RoPE+GQA KV mismatch (donor kv_dim=1024 -> recipient kv_dim=512): global Procrustes breaks (same_pos K rel_l2=1.0576, rope_shifted 1.2315); local k=20 rescues rel_l2 (0.8351/0.8540, cos 0.6943/0.6751) while dropping shifted top1 retrieval (0.1667->0.0833 K; 0.0833->0.0000 V). |
| `W10-11F` | `PK-003` | `8fe389b69d0ff022` | 4-model GPA + 3-cycle holonomy (k=32): H_3=0.0700..0.0855, held-out factual cosine 0.7563, OOD abstract drop to 0.5726 (6.25% top-1 on 3/4 cycles). |
| `W10-11G` | `PK-003` | `6e2a21868b414218` | 3.000 bpw WHT64+8-gon PTQ + 25% FFN-skip knees across 4 models: Qwen3.5-4B KL=0.2187 (mid skip +0.6006 vs early +5.0296 = 8.37x safer) vs Llama-3-3B brutal cliff (PPL 48.77->266.06, KL=1.6602 = 7.59x worse). |
| `W10-11M` | `PK-001` | `d42014a417f5c8f6` | Flat English maze boundary transfer (N=100 calibration anchors, 20 mazes/10 unseen, 12x20=240 directed decisions, Atlas3DSS/maze-nogood-boundary-transfer@6e4d21d92825): Global Procrustes (97.92% / 82.50% / 96.67%) beats local k=20 (96.67% / 73.33% / 95.21%, Ville M_t=93.72..404.27) except Llama-bound (local 95.00% vs global 91.67% mean: 90/95/90); separately, the curved gauge fixture at 6e4d21d92825 (H_3=2.6131, absent w10_11_M) flips to 100% local vs 40% global. |

## 4. Monotonic Recursive Nogood Continuation (`NG-REC-01..60` Inherited -> `NG-REC-61..76` Popped)

Inherits all `60` baseline nogoods (`NG-REC-01..60`) monotonically from `Atlas3DSS/phd-crosstalk-ml-systems-frontier` (`77c70da7ea9d`) and pops `16` new ecosystem nogoods (`4` per unit):

| ID | Unit | Slug | Verified Statement |
|---|---|---|---|
| `NG-REC-61` | `PK-001` | `rms_shell_vs_ls_mse_and_rescaled_baseline_dominance` | RMS norm matching s_rms (maps.py:296-301) beats Schonemann-Carroll TraceProcrustes s_tr (maps.py:304-311) on 131/132 Plato's Key pairs (40.00% vs 37.59%) while paying 1.25x worse MSE on our 8x2 witness to preserve radial shell norm; norm-rescaling alone lifts Relative-Rep (41.43%, 90/132), MLP (41.16%, 87/132), and Ridge (40.83%, 84/132) above orthogonal Procrustes, so orthogonal isometry cannot be claimed superior to affine or relational baselines without matched norm-shell controls. |
| `NG-REC-62` | `PK-001` | `directional_width_asymmetry_and_gpa_vs_direct_tradeoff` | Cross-model Procrustes transfer exhibits median 4.08 pp raw asymmetry (max 15.73 pp, retention asymmetry up to 22.87 pp), qwen2.5-1.5b (d=1536) fills 4/5 worst retention pairs (56.63%-58.24%), global PCA requires r=256..512 for 88.6%-97.2% retention, and r=1536 GPA (37.77%, Sec. 4.2) beats validation-selected pairwise transfer (40.34%) on only 33/132 pairs. |
| `NG-REC-63` | `PK-001` | `similarity_layer_selection_collapse_and_disjoint_holonomy_decay` | Unsupervised geometric layer selectors collapse causal transfer (Procrustes distance 9.08%, CKA 26.61%, picking L_B<=2 on 19-44 pairs) paralleling our Fisher sufficiency witness (CKA=0.999999995 at zero signal), while entity-disjoint multi-hop composition decays -78.70% across four hops (34.88% to 7.43%) paralleling Cartan holonomy and non-abelian O(d) transport. |
| `NG-REC-64` | `PK-001` | `dark_memory_prompt_control_inflation_and_unseen_answer_deficit` | Headline 24.49% dark-memory recovery (Sec. 4.3, Table 6) relies on failing_prompt where best_control (relation_mean) reaches 9.16% (net +15.33 pp, only 2.55 pp above other_failures net +12.78 pp); on clean different_entity_prompt (controls <=0.62%), unseen_answer_dark (9.12%, n=3091) trails within-model self-patching (11.81%) by -2.69 pp. |
| `NG-REC-65` | `PK-002` | `cross_corpus_joint_recall_selection_and_shared_backbone_quarantine` | Cross-corpus EN-KO alignment (2612.12233) trails EN-EN by -16.0/-17.8 pp, retains only 5.7%-6.6% of candidate facts after joint-recall screening, flips sign on Kanana-Apertus across splits, and Reid's pre-RLHF Symposion models share a single Qwen3 architecture where halving si-tokens degrades reasoning -0.154. |
| `NG-REC-66` | `PK-002` | `synthetic_lora_shuffled_null_break_and_reasoning_posttrain_cliff` | Verdict-only synthetic LoRA transfer within Qwen3.5 (2612.15723 p.7) clears prereg via two-world pooling (4B->2B also passes world 5, 1/6 single-world; rank-256 fails), live W10-11D cross-family extension (Qwen3.5-0.8B->Llama-3-3B) trails shuffled null (6.2523 vs 6.2120 NLL; unpatched 5.5416), and Borrowing Eyes (2612.22508 p.3) collapses to 1.7% on reasoning Qwen3-8B while marginal 23->25/59 gives exact paired sign-test p>=0.50 (0.50 best-case). |
| `NG-REC-67` | `PK-002` | `unlearning_audit_donor_bleed_and_retain90_contamination` | On TOFU-1B (65.0% GradDiff, ~31% NPO/IdkDPO), Catalan PK-Audit (2612.18595) raises never-exposed retain90 from 0% to 14.0% (7/50, anytime Ville M_50=2681.59 > 20 vs p_0=2%) and bleeds ~13% wrong-entity RWKU answers, proving donor answer carriage confounds unlearning recovery; W10-11D shows mid-layer cos=1.0000 (shift rel_l2=1.4587) with donor_after_shallow_unlearn_nll still 0.0 (no demonstrated donor forgetting). |
| `NG-REC-68` | `PK-002` | `audio_codec_anisotropy_and_ssm_fmri_transfer_boundaries` | Audio codec alignment (Golge 2026) demonstrates plain Ridge beats orthogonal Procrustes on almost every EnCodec/DAC/Mimi pair (paralleling Hotelling anisotropy where OLS lambda=0 gives 0 SSE), while multimodal SO(d)/Bures-Wasserstein alignment (2612.02712) weakens on recurrent SSMs (Nemotron) and requires per-subject 7T fMRI pretraining. |
| `NG-REC-69` | `PK-003` | `gpa_gauge_rotated_superposition_and_identity_reference_hub_confound` | TransLatent (2612.09098 pp.1-2,9) aligns 478/507 SAE features across the 6 core models (15 pairs) while matched individual neurons yield 0.06 median write cosine (Gower O(d) gauge freedom), Claire Wang proves model-free identity references retain 94.8% on shared facts (~7% disjoint), and Ulukaya drops 89% to 48% OOD with 100-doc SVD collapse. |
| `NG-REC-70` | `PK-003` | `kv_swarm_copied_words_null_and_rope_gqa_dimension_break` | Universal Neuralese (2612.08683) adds zero significant gain over 16 copied words alone on HotpotQA, MBPP generation, HumanEval, or GSM8K and requires identical d=2048 width; live-silicon W10-11E (RoPE+GQA 1024 to 512) breaks global Procrustes (rel_l2=1.0576/1.2315) while k=20 local rescues rel_l2 (0.8351/0.8540) yet drops shifted top1 retrieval (0.1667->0.0833 K; 0.0833->0.0000 V). |
| `NG-REC-71` | `PK-003` | `bosless_position0_sink_and_zero_grad_rotation_crossfamily_wall` | Vernij's Plato's Imprint diagnoses BOS-less position-0 rank-1 sinks with permanent donor-free m=100 Mistral->Qwen7B Table 1 recovery at 39% overall, 49.2% dark, 20% absent, 10% shuffled, 95% preservation (whereas Fig. 4 49.2%->86.0% and 15.7%->29.7% are online trajectory scale sweeps, not donor-off), while Ide et al.'s zero-gradient rotation degrades 2B coding and fails cross-family. |
| `NG-REC-72` | `PK-003` | `atlas_serialized_base_omission_ptq_cliff_and_flat_vs_curved_knee` | Symmetric S=0 audit of Atlas silicon exposes that the 2.125 KB INT4 local core excludes tangent bases, Wall 2 rank-4 tear runs 0.6250 (N_k=128) to 0.2812 (512), Wall 5 raw first >0 occurs at Qwen K=2 (+0.07489) / Llama K=3 (+0.07265) and K=12 hits +12.62598 Qwen (erank 11.807) vs +3.62951 Llama (erank 11.927), W10-11F GPA drops 0.7563 to 0.5726 OOD, W10-11G 3.000 bpw PTQ hits 7.59x worse KL on Llama-3-3B (1.6602 vs 0.2187), and W10-11M (N=100 anchors, 20 mazes/10 unseen) shows global Procrustes (97.92%) beats local k=20 (96.67%) on flat text (Llama-bound 91.67% global vs 95.00% local), while the separate curved fixture at 6e4d21d92825 (H_3=2.6131) flips to 100% local vs 40% global. |
| `NG-REC-73` | `PK-004` | `safety_gate_attenuation_auroc_trap_and_zero_shot_refusal_break` | CRT safety transfer (2612.11053) keeps 0.956-0.993 AUROC while OOD StrongREJECT drops to 67.3% (62.0% at 8L, 51.4% sans OR-Bench-80k) as gate scores attenuate 0.94 to 0.45-0.70 (single-turn only); Gupta matches single-state safety via uniform scaling, Lie misses lie/sandbagging probes, Palnitkar observes guardrail erosion, and live W10-11C (3 models, 6 pairs) records near-zero zero-shot refusal cosines (-0.0123 to +0.0095 global; +0.0057 to +0.0772 k=24; no binary refusal threshold recorded). |
| `NG-REC-74` | `PK-004` | `norm_matched_noise_knockout_and_outlier_channel_cka_distortion` | Claire Wang's Sciscape audits show norm-matched noise recovers ~3/4 of dark memories on 0.5-1B Qwen (recipient mean key 9.3%, knockout ratio 1.34) and Gemma-3-1B outlier channels hold 48%-98% of squared norm (halving CKA), proving aggregate recovery counts and unclipped Euclidean metrics cannot separate donor transfer from noise elicitation or outlier dominance. |
| `NG-REC-75` | `PK-004` | `usersona_self_report_vs_behavioral_treatment_and_template_confound` | Usersonas (2612.29034 pp.3,21 summaries; Table 38 p.87 Gemma 4 31B) demonstrates private logs report adult on 25/25 while addressing the user as a child 46% under Sonnet judge (26% GPT-5 judge; 83% vs 51% Santa hedge/yes across system conditions), template tokens carry 27%-46% of probe warmth reading vs <=14% from assistant replies, and user/assistant emotion directions overlap weakly (cos 0.18-0.38) despite r=0.59-0.89 shared geometry. |
| `NG-REC-76` | `PK-004` | `four_level_geometric_functional_dissociation_and_inert_filler_probing` | Four Levels (2612.06379) proves value dilemmas retain 0.73-0.92 CKA with only +5.7 pp functional lift while linear probes decode decisions at causally inert filler tokens, matching Parfenov and Parab's 41% to 4.5% collapse at peak-similarity layers and Meyer Part 2's 2/5 above-baseline (+ third directional, n=10) layer-band result, reinforcing Fisher sufficiency against static geometric alignment. |

## What We Cannot Say

- `certifies_zero_unknowns: false`. Eight bot-gated/403 URLs (`PyPI`, `X`, `Medium`) were never bypassed and remain excluded from empirical claims; all `20` locked Stage-0 gates (`U1-U5` across `PK-001..PK-004`) remain unexecuted beyond sealed `W10-11C/D/E/F/G/M`.
