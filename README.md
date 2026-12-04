# LLM inference energy: CLEER, EcoLogits and Joule/Oviedo compared

Reproducible Jupyter notebooks that compare three published ways of estimating the energy used by large-language-model
inference, for Anthropic Claude and OpenAI GPT models and for five office tasks:

| Method | Unit | What it is |
|---|---|---|
| **CLEER** (Sustainable AI Group, release 2026-09-09) | energy per *session* | Published per-model figures for 6 workloads (chat/agentic x light/typical/heavy). Per-token intensities and token counts are not published. |
| **EcoLogits** v0.11.2 (mlco2/ecologits) | energy per *request* | Bottom-up model: total parameters set the GPU count, active parameters set energy per output token. Reimplemented here. |
| **Joule/Oviedo et al. 2026** | energy per *query* | Throughput-based Monte Carlo (PUE x node power x tokens / measured tokens-per-second) for >200B open models. Reproduced here. |

All energies are full-facility (data-centre PUE included), in watt-hours (Wh).

## Repository contents

```
.
├── cleer_energy_calculator.ipynb        main notebook (sections 1-11)
├── scenario_crosscheck_internship.ipynb companion: internship vs updated token budgets
├── fetch_cleer_data.py                   downloads the CLEER data from a pinned commit (SHA-256 verified)
├── cleer_data/                           EcoLogits, Joule/Oviedo and scenario inputs (CLEER files downloaded here)
├── results/                              snapshot of all generated tables
│   └── figures/                          snapshot of all generated figures
├── requirements.txt
├── LICENSE                               CC BY-NC 4.0
├── LICENSES/MPL-2.0.txt                  licence of cleer_data/ecologits_vendor.json
└── NOTICE                                licensing details and sources to cite
```

`cleer_energy_calculator.ipynb`:

1. Sections 1-7: load and check the CLEER release (52 models x 6 workloads), look up session energy, report
   estimation basis and confidence, and plot energy by model, by component and by workload tier.
2. Section 8: Claude three-way comparison at a matched 100,000-output-token agentic session
   (8.1 EcoLogits reimplementation, 8.2 Joule/Oviedo reproduction, 8.6 validation against GPU measurements of open
   models, 8.7 hardware sensitivity, 8.9 token caveat).
3. Section 9: summary of the Claude comparison.
4. Section 10: the same comparison for 17 OpenAI models, including a batch-size check against CLEER's direct
   measurements of gpt-oss.
5. Section 11: five office tasks (email search, email drafting, meeting minutes, 10-page summary, long report) with
   literature-anchored token budgets, for every GPT model.

`scenario_crosscheck_internship.ipynb` compares an independent ("internship") set of office-task token budgets with
the section-11 ("updated") budgets. It executes the main notebook's code silently, so it needs that notebook,
`fetch_cleer_data.py` and `cleer_data/` in the same directory.

## Quick start

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
jupyter lab cleer_energy_calculator.ipynb
```

The CLEER data is not distributed with this repository (see Licence). The first code cell of the main notebook
downloads the four CLEER files from commit `457c70e` of `sustainableaigroup/CLEER` and checks their SHA-256 digests;
`python fetch_cleer_data.py` does the same from the command line. Internet access to `raw.githubusercontent.com` is
needed once.

Run all cells. Figures and tables are written to the repository root (ignored by git); `results/` holds the reference
snapshot produced from the committed code. The Monte Carlo is seeded, so a re-run reproduces the snapshot.
Tested with Python 3.11, numpy 2.4, pandas 2.3, matplotlib 3.11 and nbformat 5.11.

## Main results

### Reproduction check (Joule/Oviedo)

| Output tokens (median) | This reproduction | Paper |
|---|---|---|
| 300 | 0.294 Wh | 0.31 Wh |
| ~5,000 | 3.515 Wh | 3.91 Wh |

### Validation against GPU measurements of open models

Five measurements (ML.ENERGY v2.0/v3.0; Caravaca et al. 2025), 300 output tokens:

| | Within 2x of measurement | Geometric-mean predicted / measured |
|---|---|---|
| Joule/Oviedo | 4 of 5 | 1.11 |
| EcoLogits | 2 of 5 | 2.36 |

![Validation]({{artifact:art_c850b340-a392-4d15-9974-f68d9ab6d122}})

### Claude, 100,000-output-token agentic session vs CLEER Agentic-Typical

| Comparison | Ratio to CLEER |
|---|---|
| EcoLogits default (80 GB GPUs, FP16), >200B models | 12.1-45.1x |
| EcoLogits with 192 GB GPUs at FP8, >200B models | 1.6-11.3x |
| EcoLogits default, Claude Haiku 4.5 | 1.7-4.7x |
| Joule/Oviedo >200B median (61.4 Wh; IQR 41.4-223.0 Wh) | 0.8-4.9x |

Most of the EcoLogits excess comes from its GPU-count term (80 GB GPUs at FP16), not from embodied emissions.

![Claude comparison]({{artifact:art_371c2983-061d-4f68-84e8-8630b84dc8d1}})

### OpenAI models, same session

| Comparison | Ratio to CLEER |
|---|---|
| EcoLogits default, >200B / <=200B closed models | 4.1-43.9x / 3.6-75.1x |
| EcoLogits with 192 GB GPUs at FP8, >200B / <=200B | 0.5-11.0x / 2.5-9.4x |
| Joule/Oviedo median, >200B | 1.2-5.8x |
| gpt-oss-120B / gpt-oss-20B energy ratio at batch 384 | CLEER (measured) 1.05; EcoLogits 1.0 |

![OpenAI comparison]({{artifact:art_0c8c0616-feab-4e2a-b399-57ef7efb3ba8}})

### Office tasks (section 11)

| Task | Input / output tokens (central) | Token anchor | Joule/Oviedo >200B median | GPT-4o, EcoLogits adjusted | Adjusted range across GPT models |
|---|---|---|---|---|---|
| Email search | 3,137 / 60 | EnronQA (arXiv:2505.00263), top-5 retrieval | 0.32 Wh | 0.32 Wh | 0.035-1.05 Wh |
| Email drafting | 516 / 170 | EcoLogits / Masley task examples | 0.30 Wh | 0.17 Wh | 0.018-0.54 Wh |
| Meeting minutes (long meeting) | 14,830 / 496 | ELITR Minuting Corpus (AutoMin) | 3.57 Wh | 1.68 Wh | 0.18-5.44 Wh |
| Document summary (10 pages) | 6,668 / 293 | Cohan et al. 2018 (arXiv/PubMed) | 1.64 Wh | 0.80 Wh | 0.088-2.61 Wh |
| Long report | 1,000 / 8,660 | EcoLogits 5-page / long-document examples | 8.16 Wh | 6.27 Wh | 0.68-20.3 Wh |

"EcoLogits adjusted" uses 192 GB GPUs at FP8 and counts input tokens at 1/8 of an output token (range 1/12-1/5).
The lowest model is gpt-oss-20B and the highest GPT-5.5 / GPT-5.6 Sol (identical EcoLogits architectures) in every
task: a ~30x spread. Adding 4,700 hidden reasoning tokens multiplies the email-search estimate by 79x and the
long report by 1.5x.

![Office tasks]({{artifact:art_4ec482c1-80c1-4ff9-b945-b77bf838bc23}})

### Internship vs updated token budgets (companion notebook)

| Task | Output tokens, internship / updated | Energy ratio internship / updated (GPT-4o; Joule/Oviedo) |
|---|---|---|
| Email drafting | 180 / 170 | 1.04; 1.05 |
| Document summary | 350 / 293 | 1.05; 1.14 |
| Long report | 900 / 8,660 | 0.12; 0.18 |
| Meeting, transcript as LLM output | 5,000 / 496 | 2.2; 1.08 |
| Meeting, transcript as input (AMI summary out) | 428 / 496 | 0.45; 0.53 |

![Cross-check]({{artifact:art_5f36efc1-cd3b-4266-9d6e-0af95cea2cb6}})

## Conventions and assumptions

* CLEER is used only at session level; no per-token values are reconstructed from it.
* Joule/Oviedo is applied only to models with >200B total parameters, using the pooled baseline of DeepSeek-R1,
  Llama 3.1 405B and Llama 3.1 Nemotron Ultra 253B, with a x1.15 host-and-idle uplift. For comparisons at a fixed
  token count the output length is fixed rather than sampled.
* Closed-model parameter counts are EcoLogits' estimates; they are not disclosed by the providers.
* Token conversions use 1.33 tokens per word and 4 characters per token.
* The input-token weight (1/8 of an output token) is a project convention, not a measured value.

## Limitations

* No closed model has a public energy measurement, so no closed-model estimate here is validated directly.
* CLEER figures for closed models are proxy estimates (confidence 0.13-0.89) and its token assumptions are not
  published, so a session cannot be mapped exactly onto the other two methods.
* The Nemotron Ultra throughput point in the Joule/Oviedo baseline ignores input length.
* Speech recognition, retrieval and embedding steps of the office tasks are not included.

## References

* CLEER, Sustainable AI Group. https://github.com/sustainableaigroup/CLEER (commit `457c70e`).
* EcoLogits, mlco2. https://github.com/mlco2/ecologits (v0.11.2, commit `ec1a735`).
* Oviedo et al., "Energy use of AI inference, efficiency pathways, and test-time scaling", *Joule* (2026),
  doi:10.1016/j.joule.2026.102430; arXiv:2509.20241.
* ML.ENERGY Leaderboard v2.0 / v3.0; Caravaca et al. (2025), as tabulated in Oviedo et al. Table 1.
* EnronQA, arXiv:2505.00263. ELITR Minuting Corpus (LREC 2022). Cohan et al. (2018), NAACL.
  Gidiotis & Tsoumakas, arXiv:2004.06190. Zhu et al. (2020), arXiv:2004.02016 (AMI statistics).

Full source lists for each token anchor are in `cleer_data/scenario_anchors.json`.

## Licence

Copyright 2026 The llm-inference-energy contributors.

Except where noted, the contents of this repository (notebooks, `fetch_cleer_data.py`, documentation, the scenario and
Joule/Oviedo input files, and the tables and figures in `results/`) are licensed under
[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) (`LICENSE`): reuse and adaptation are permitted for
non-commercial purposes, with attribution.

* `cleer_data/ecologits_vendor.json` holds parameters transcribed from EcoLogits and stays under the Mozilla Public
  License 2.0 (`LICENSES/MPL-2.0.txt`), as MPL-2.0 requires.
* The CLEER data (CC BY-NC 4.0, Sustainable AI Group) is not redistributed; it is downloaded by `fetch_cleer_data.py`.
  The tables and figures in `results/` contain values derived from it.

Details per file are in `NOTICE` and `cleer_data/README.md`.

## Creating the git repository

```bash
cd llm-inference-energy
git init -b main
git add .
git commit -m "Initial commit: LLM inference energy comparison notebooks"
# git remote add origin <your-remote-url> && git push -u origin main
```
