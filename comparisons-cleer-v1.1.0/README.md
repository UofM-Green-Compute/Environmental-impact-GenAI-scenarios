# comparisons-cleer-v1.1.0

Comparison of CLEER (release 1.1.0), EcoLogits (v0.11.2) and Joule/Oviedo et al. (2026) for the eight GPT models
OpenAI released in 2026 and seven workloads, with uncertainties. Each method is applied once, as published, and only
then compared. All energies are full-facility, in Wh; central values are means (totals over many requests add up
means) with 90% intervals.

```
comparisons-cleer-v1.1.0/
├── gpt2026_three_methods_office_tasks.ipynb   the notebook (sections 0-6 + appendix)
├── fetch_cleer_data.py                         downloads CLEER release 1.1.0 (commit ed242ea, SHA-256 verified)
├── auxiliary_data/                             EcoLogits, Joule/Oviedo, token-budget and output-length inputs
│                                               (CLEER files are downloaded here and ignored by git)
└── results/                                    figures and tables written by the notebook (ignored by git)
```

| Section | Content |
|---|---|
| 0 | Scope: ideas, the eight 2026 GPT models, seven workloads with literature token budgets, how reasoning is treated |
| 1 | CLEER: methodology, release checks (8, all pass), confidence and proxies, energy split, mapping to the workloads |
| 2 | EcoLogits: methodology, re-implementation check, hardware sensitivity |
| 3 | Joule/Oviedo: methodology, reproduction of the paper, the energy boundary, check against measured open models |
| 4 | The email tasks in detail: what moves each method's estimate |
| 5 | All tasks, all results, uncertainty decomposition, reasoning switched on |
| 6 | The agentic coding session in detail, with cache-aware sensitivity checks |
| Appendix | Cross-check of the token-distribution convention for one task |

Workloads: email search, email drafting, meeting minutes, document summary (paper → abstract), long-form summary
(Jegham et al. 2025 benchmark setting), long report, and one agentic coding session (token budget from Hausfather
2026, *The real energy use of agentic AI*).

## Running

From this folder (the notebook uses paths relative to it):

```bash
uv run jupyter lab gpt2026_three_methods_office_tasks.ipynb
# or, without opening Jupyter (executed copy saved in results/):
uv run jupyter nbconvert --to notebook --execute --output-dir results gpt2026_three_methods_office_tasks.ipynb
```

The first code cell downloads the CLEER release 1.1.0 files into `auxiliary_data/` (internet access to
`raw.githubusercontent.com` needed once). The Monte Carlo is seeded, so a re-run reproduces the numbers below.

## Main results

GPT-5.4, mean energy per task in Wh (90% interval). Output tokens are exponentially distributed (the shape used by
Oviedo et al.) with mean equal to the literature value; "reasoning on" adds 6,781 hidden output tokens on average
(the paper's traditional → test-time shift).

| Task (input / output tokens) | CLEER | EcoLogits | Joule/Oviedo | Joule/Oviedo, reasoning on |
|---|---|---|---|---|
| Email search (3,137 / 60) | 0.60 (0.43–2.7) | 0.18 (0.0084–0.54) | 0.27 (0.0034–0.97) | 22 (0.34–97) |
| Email drafting (516 / 170) | 0.60 (0.43–2.7) | 0.50 (0.024–1.5) | 0.29 (0.0079–1.0) | 9.8 (0.29–41) |
| Meeting minutes (14,830 / 496) | 0.60 (0.43–2.7) | 1.5 (0.073–4.5) | 3.8 (0.027–16) | 50 (0.39–228) |
| Document summary (6,668 / 293) | 0.60 (0.43–2.7) | 0.87 (0.046–2.7) | 1.6 (0.015–6.0) | 32 (0.39–145) |
| Long-form summary (10,000 / 1,500) | 0.60 (0.43–2.7) | 4.4 (0.21–13) | 9.0 (0.083–38) | 46 (0.45–214) |
| Long report (1,000 / 8,660) | 0.60 (0.43–2.7) | 26 (1.3–78) | 15 (0.41–65) | 27 (0.66–117) |
| Agentic session (10 M total, 96% cache reads) | 49 (17–243) | 133 (47–282) | 1135 (7.9–3887) | unchanged |

* The methods agree best for the email tasks (within 1.7-3.4x for the large models) and disagree most for long outputs
  and the agentic session (15-210x): the spread between methods is the dominant systematic uncertainty.
* CLEER resolves models but not tasks; Joule/Oviedo resolves tasks but not models; EcoLogits resolves both through
  assumed sizes and ignores input tokens.
* Reasoning dominates short tasks: 34-116x for the email tasks, 1.8x for the long report.
* Agentic session: 96% of its tokens are cache reads, which none of the methods prices explicitly. With cache reads at
  10% of fresh input (sensitivity check) EcoLogits and Joule/Oviedo move to within 2x of Hausfather's own estimate of
  600 Wh (250-1,200) per median session.

## Differences from comparisons-cleer-v1.0.0

* CLEER release 1.1.0 instead of 1.0.0: in release 1.0.0 `models.json` and `cleer-dashboard-data.csv` disagree for
  most rows; release 1.1.0 passes all consistency checks (section 1.1).
* 2026 GPT models only; seven workloads including a long-form summary and an agentic session.
* Each method is applied once as published (EcoLogits with its default hardware, output tokens only); the
  192 GB / 8-bit hardware and input-token weight appear only as labelled sensitivity checks.
* Output tokens are drawn from an exponential distribution and all central values are means.

## References

* CLEER, Sustainable AI Group, https://github.com/sustainableaigroup/CLEER (release 1.1.0, commit `ed242ea`).
* EcoLogits, mlco2, https://github.com/mlco2/ecologits (v0.11.2, commit `ec1a735`).
* Oviedo et al., "Energy use of AI inference, efficiency pathways, and test-time scaling", *Joule* (2026),
  doi:10.1016/j.joule.2026.102430; arXiv:2509.20241.
* Elsworth et al., "Measuring the environmental impact of delivering AI at Google scale", arXiv:2508.15734 (2025).
* Jegham et al., "How Hungry is AI? Benchmarking Energy, Water, and Carbon Footprint of LLM Inference",
  arXiv:2505.09598 (2025).
* Z. Hausfather, "The real energy use of agentic AI", The Climate Brink (5 August 2026).
* ML.ENERGY Leaderboard v2.0 / v3.0; Caravaca et al. (2025), as tabulated in Oviedo et al. Table 1.
* Token anchors: see `auxiliary_data/scenario_anchors.json`. Output lengths: arXiv:2507.05123, arXiv:2506.08686,
  arXiv:2601.15556, arXiv:2601.04424.

Licensing follows the repository `LICENSE` and `NOTICE`: CC BY-NC 4.0, except `auxiliary_data/ecologits_vendor.json`
(MPL-2.0); the CLEER data (CC BY-NC 4.0) is downloaded, not redistributed.
