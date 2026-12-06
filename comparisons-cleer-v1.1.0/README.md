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
| 3 | Joule/Oviedo: methodology (official-code parameters), reproduction of the paper, the energy boundary, check against measured open models |
| 4 | The email tasks in detail: what moves each method's estimate |
| 5 | All tasks, all results, uncertainty decomposition, reasoning switched on |
| 6 | The agentic coding session in detail, with cache-aware sensitivity checks and Joule/Oviedo's input-token variant (Supplemental Note S3) |
| 7 | Final results: tables of the mean energy per workload task (GPT-5.4, all models, agentic variants) |
| Appendix A | Cross-check of the token-distribution convention for one task |
| Appendix B | Joule/Oviedo: paper text vs the official code, and what the differences change |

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

GPT-5.4, mean energy per task in Wh (90% interval); section 7 of the notebook tabulates all models. Output tokens are exponentially distributed (the shape used by
Oviedo et al.) with mean equal to the literature value; "reasoning on" adds 6,781 hidden output tokens on average
(the paper's traditional → test-time shift).

| Task (input / output tokens) | CLEER | EcoLogits | Joule/Oviedo | Joule/Oviedo, no input | Joule/Oviedo, reasoning on |
|---|---|---|---|---|---|
| Email search (3,137 / 60) | 0.60 (0.43–2.7) | 0.18 (0.0084–0.54) | 0.26 (0.0042–0.92) | 0.097 (0.0037–0.33) | 21 (0.41–85) |
| Email drafting (516 / 170) | 0.60 (0.43–2.7) | 0.50 (0.024–1.5) | 0.26 (0.0090–0.92) | 0.25 (0.0091–0.85) | 9.1 (0.32–36) |
| Meeting minutes (14,830 / 496) | 0.60 (0.43–2.7) | 1.5 (0.073–4.5) | 3.8 (0.033–14) | 0.67 (0.027–2.3) | 48 (0.48–200) |
| Document summary (6,668 / 293) | 0.60 (0.43–2.7) | 0.87 (0.046–2.7) | 1.6 (0.019–5.7) | 0.42 (0.016–1.4) | 31 (0.48–127) |
| Long-form summary (10,000 / 1,500) | 0.60 (0.43–2.7) | 4.4 (0.21–13) | 8.9 (0.10–34) | 1.9 (0.074–6.9) | 45 (0.55–188) |
| Long report (1,000 / 8,660) | 0.60 (0.43–2.7) | 26 (1.3–78) | 14 (0.47–57) | 10 (0.38–39) | 25 (0.76–103) |
| Agentic session (10 M total, 96% cache reads) | 49 (17–243) | 133 (47–282) | 1236 (10–3711) | 62 (10–173) | unchanged |

* The methods agree best for the email tasks (within 1.6-3.4x for the large models) and disagree most for long outputs
  and the agentic session (15-210x): the spread between methods is the dominant systematic uncertainty.
* Joule/Oviedo is shown twice: with each task's input and with the input fixed at the paper's 500 tokens ("no input").
  The difference is the extrapolation of its throughput regression to long inputs; for the agentic session it is a
  factor of 20 (1,236 vs 62 Wh), and without input the three methods agree within 1.8-9.8x.
* CLEER resolves models but not tasks; Joule/Oviedo resolves tasks but not models; EcoLogits resolves both through
  assumed sizes and ignores input tokens.
* Reasoning dominates short tasks: 33-116x for the email tasks, 1.8x for the long report.
* Agentic session: 96% of its tokens are cache reads, which none of the methods prices explicitly. With cache reads at
  10% of fresh input (sensitivity check) EcoLogits and Joule/Oviedo move to within 2x of Hausfather's own estimate of
  600 Wh (250-1,200) per median session.

## Differences from comparisons-cleer-v1.0.0

* CLEER release 1.1.0 instead of 1.0.0: in release 1.0.0 `models.json` and `cleer-dashboard-data.csv` disagree for
  most rows; release 1.1.0 passes all consistency checks (section 1.1).
* 2026 GPT models only; seven workloads including a long-form summary and an agentic session.
* Joule/Oviedo uses the throughput data and node-power settings of the paper's official code
  (github.com/microsoft/aienergy_simulation, commit cc9dc82), which reproduces its published numbers exactly, and the
  paper text's PUE range (1.05-1.40, suited to hyperscale data centres; the code's 1.05-1.60 gives 7% more).
  Appendix B lists every difference between text and code and what it changes.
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
