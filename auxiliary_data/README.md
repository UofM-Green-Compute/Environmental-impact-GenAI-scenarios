# auxiliary_data/

Input data for the notebooks.

| File | Content | Origin | Licence | In repository |
|---|---|---|---|---|
| `models.json` | Model metadata, estimation basis, confidence, proxies | CLEER @ `457c70e` | CC BY-NC 4.0 | no: downloaded by `fetch_cleer_data.py` |
| `cleer-dashboard-data.csv` | 52 models x 6 workloads, per-session energy and components | CLEER @ `457c70e` | CC BY-NC 4.0 | no: downloaded |
| `meta.json` | Release metadata (schema 1.0.0, engine CLEER-Text-0826) | CLEER @ `457c70e` | CC BY-NC 4.0 | no: downloaded |
| `schema.md` | Column definitions | CLEER @ `457c70e` | CC BY-NC 4.0 | no: downloaded |
| `PROVENANCE.txt` | Commit, source and download time, written by the fetch script | generated | CC BY-NC 4.0 | no: generated |
| `ecologits_vendor.json` | EcoLogits parameters, PUE/WUE defaults, electricity mix, model architectures | EcoLogits v0.11.2 @ `ec1a735` | MPL-2.0 | yes |
| `oviedo_vendor.json` | Throughput regression points, node configurations and priors of Oviedo et al. | Joule 2026 (doi:10.1016/j.joule.2026.102430) | CC BY-NC 4.0 (values from the paper; cite it) | yes |
| `scenario_anchors.json` | Token budgets for five office tasks, with literature anchors | this repository | CC BY-NC 4.0 | yes |

To download the CLEER files without opening a notebook: `python fetch_cleer_data.py`.
