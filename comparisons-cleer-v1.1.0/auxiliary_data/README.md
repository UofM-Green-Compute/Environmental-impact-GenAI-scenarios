# auxiliary_data/

Input data for `gpt2026_three_methods_office_tasks.ipynb`.

| File | Content | Origin | Licence | In repository |
|---|---|---|---|---|
| `models.json` | Model metadata, estimation basis, confidence, proxies, default and verbosity-adjusted results | CLEER @ `ed242ea` (release 1.1.0) | CC BY-NC 4.0 | no: downloaded by `fetch_cleer_data.py` |
| `cleer-dashboard-data.csv` | 51 models x 6 workloads, per-session energy and components (used for the release checks) | CLEER @ `ed242ea` | CC BY-NC 4.0 | no: downloaded |
| `meta.json` | Release metadata (schema 1.1.0, engine CLEER-Text-0926, grid 640 gCO2e/kWh, SHA-256 of `models.json`) | CLEER @ `ed242ea` | CC BY-NC 4.0 | no: downloaded |
| `schema.md` | Column definitions, schema 1.1.0 | CLEER @ `ed242ea` | CC BY-NC 4.0 | no: downloaded |
| `PROVENANCE.txt` | Commit, source and download time, written by the fetch script | generated | CC BY-NC 4.0 | no: generated |
| `ecologits_vendor.json` | EcoLogits parameters, PUE/WUE defaults, electricity mix, model architectures | EcoLogits v0.11.2 @ `ec1a735` | MPL-2.0 | yes (identical to `comparisons-cleer-v1.0.0`) |
| `oviedo_vendor.json` | Throughput benchmark points, node configurations and priors of Oviedo et al., as used in the paper's official code; Supplemental Note S3 input weight and published S3 medians; Table S1 points absent from the code (sensitivity only); list of paper-text differences | Joule 2026 (doi:10.1016/j.joule.2026.102430); github.com/microsoft/aienergy_simulation, commit cc9dc82 (`model_throughput_DB.csv`, scripts) | MIT (official code and data); cite the paper | no (v1.0.0 used the paper's Table S1 and text priors) |
| `scenario_anchors.json` | Token budgets for the five office tasks, with literature anchors | this repository | CC BY-NC 4.0 | yes (identical to `comparisons-cleer-v1.0.0`) |
| `llm_vs_human_output_length.csv` | LLM output length versus human reference length (summaries, abstracts, short answers) | arXiv:2507.05123 (Table 16), arXiv:2506.08686 (Table 2), arXiv:2601.15556 (App. A.1) | CC BY-NC 4.0 (values from the papers; cite them) | yes |

To download the CLEER files without opening the notebook: `python fetch_cleer_data.py` (from this folder).
