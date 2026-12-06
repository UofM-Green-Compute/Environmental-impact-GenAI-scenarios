# LLM inference energy: CLEER, EcoLogits and Joule/Oviedo compared

This repository contains Jupyter notebooks that compare three published ways of estimating the energy used by GenAI / large-language-model
inference, with examples for Anthropic Claude and OpenAI GPT models, considering different scenarios in terms of office tasks. 
The papers used are: 

| Method | Link | Unit | What it is |
|---|---|---|---|
| **CLEER** (Sustainable AI Group, release 2026-09-09) | <https://cleerdash.sustainableaigroup.com/> | energy per *session* | Published per-model figures for 6 workloads (chat/agentic x light/typical/heavy). Querying per-token intensities and token counts are not published. |
| **EcoLogits** v0.11.2 | <https://ecologits.ai/latest/> | energy per *request* | Bottom-up model: total parameters determine how many GPUs are used, and active parameters determine energy per output token. Methods re-implemented here. |
| **Joule/Oviedo et al. 2026** | <https://www.cell.com/joule/fulltext/S2542-4351(26)00114-5> | energy per *query* | Throughput-based Monte Carlo (PUE x node power x tokens / measured tokens-per-second) for >200B open models. Reproduced here. |

All energies obtained include the data-centre PUE (Power Usage Efficiency, the total energy use over the energy use for the compute, in this case the GPUs), and are expressed in watt-hours (Wh).

Part of this work is based on the EPSRC summer internship by Celeste Troncone based on **Joule/Oviedo et al. 2026**, [insert funding acknowledgments].  

## Repository contents

Each comparison lives in its own self-contained folder, named after the CLEER release it uses. The Python
environment, licences and this README are shared.

```
.
```
├── comparisons-cleer-v1.1.0/               2026 GPT models, seven workloads, CLEER release 1.1.0
│   ├── gpt2026_three_methods_office_tasks.ipynb
│   ├── fetch_cleer_data.py                 downloads CLEER release 1.1.0 (commit ed242ea, SHA-256 verified)
│   ├── auxiliary_data/
│   └── results/
├── comparisons-cleer-v1.1.0/              comparison using the CLEER release of 2026-09-09
│   ├── cleer_energy_calculator.ipynb        earlier cross-check notebook 
│   ├── scenario_crosscheck_internship.ipynb companion: internship results vs updated token budgets
│   ├── fetch_cleer_data.py                   downloads the CLEER data from a pinned commit (SHA-256 verified)
│   ├── auxiliary_data/                       EcoLogits, Joule/Oviedo and scenario inputs (CLEER files also downloaded here)
│   └── results/                              generated tables and figures (empty in the repository)
├── requirements.txt                          dependencies for pip
├── pyproject.toml, uv.lock                   the same dependencies for uv (exact versions pinned in uv.lock)
├── LICENSE                                   CC BY-NC 4.0
├── LICENSES/MPL-2.0.txt                      licence of the ecologits_vendor.json files
└── NOTICE                                    licensing details and sources to cite
```

### comparisons-cleer-2026-09

The notebook `cleer_energy_calculator.ipynb` uses CLEER (release 1.1.0), :

1. Sections 1-7: load and check the CLEER release (52 models x 6 workloads), look up session energy, report
   estimation basis and confidence, and plot energy by model, by component and by workload tier.
2. Section 8: Claude three-way comparison for a matched 100,000-output-token agentic session
   (8.1 EcoLogits reimplementation, 8.2 Joule/Oviedo reproduction, 8.6 validation against GPU measurements of open
   models, 8.7 hardware sensitivity, 8.9 token caveat).
3. Section 9: plotting summary of the Claude comparison.
4. Section 10: the same comparison for 17 OpenAI models, including a batch-size check against CLEER's direct
   measurements of gpt-oss (open weights model).
5. Section 11: five common office tasks (email search, email drafting, meeting minutes, 10-page summary, long report) with
   literature-anchored token budgets, for the GPT models, according to the three methodologies.

The notebook `scenario_crosscheck_internship.ipynb` compares the set of office-task token budgets obtained during the internship with the section-11 ("updated") budgets. Since it executes the main notebook's code, it needs to be in the same directory as that notebook,
`fetch_cleer_data.py` and `auxiliary_data/`. It also contains some explanation to reconcile the ones where there is no agreement. 

### comparisons-cleer-v1.1.0

The notebook `gpt2026_three_methods_office_tasks.ipynb` applies CLEER (release 1.1.0), EcoLogits and Joule/Oviedo, once each, to the eight GPT models released in 2026 and seven workloads:  five office tasks, a long-form summary benchmark from Jegham et al. 2025, and one agentic coding session sized from Hausfather 2026, with a first attempt at uncertainties.

For a detailed description, see `comparisons-cleer-v1.1.0/README.md`.

## Quick start

Run the notebooks from inside their comparison folder, since they use paths relative to it.

Example for the first notebook (change to the name of the notebook you want to run), with pip:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cd comparisons-cleer-v1.1.0
jupyter lab cleer_energy_calculator.ipynb
```

Or with [uv](https://docs.astral.sh/uv/getting-started/installation/), in one step:

```bash
cd comparisons-cleer-2026-09
uv run jupyter lab cleer_energy_calculator.ipynb
```

On the first run uv installs Python 3.11 if needed, creates `.venv/` in the repository root and installs the exact dependency versions pinned
in `uv.lock`. With uv, prefix the other commands in this README with `uv run`, for example
`uv run python fetch_cleer_data.py`. To run a notebook without opening Jupyter (the executed copy, with outputs, is
saved in `results/` and the original notebook is left unchanged):

```bash
uv run jupyter nbconvert --to notebook --execute --output-dir results cleer_energy_calculator.ipynb
```

The CLEER data is not distributed with this repository (see Licence). The first code cell of the main notebook
downloads the four CLEER files from commit `457c70e` of `sustainableaigroup/CLEER` and checks their SHA-256 digests;
`python fetch_cleer_data.py` does the same from the command line. Internet access to `raw.githubusercontent.com` is
needed once.

You should be able to all cells. Figures and tables are written to `results/` (ignored by git). The Monte Carlo is seeded, so a re-run reproduces the same numbers.
Tested with Python 3.11, numpy 2.4, pandas 2.3, matplotlib 3.11 and nbformat 5.11.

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
* Jegham et al., arXiv:2505.09598; Z. Hausfather, "The real energy use of agentic AI", The Climate Brink (2026); Elsworth et al., arXiv:2508.15734.

Full source lists for each token anchor are in `comparisons-cleer-v1.0.0/auxiliary_data/scenario_anchors.json` and `comparisons-cleer-v1.1.0/auxiliary_data/scenario_anchors.json`.

## Licence

Copyright 2026 Caterina Doglioni, Alejandro Gallego Schmid, John Vass De Zomba, Celeste Troncone

Except where noted, the contents of this repository (notebooks, `fetch_cleer_data.py`, documentation, the scenario and
Joule/Oviedo input files, and the tables and figures in each `results/` folder) are licensed under
[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) (`LICENSE`): reuse and adaptation are permitted for
non-commercial purposes, with attribution.

* `auxiliary_data/ecologits_vendor.json` in each comparison folder holds parameters transcribed from EcoLogits and stays under the Mozilla Public
  License 2.0 (`LICENSES/MPL-2.0.txt`), as MPL-2.0 requires.
* The CLEER data (CC BY-NC 4.0, Sustainable AI Group) is not redistributed; it is downloaded by `fetch_cleer_data.py`.
  The tables and figures in the `results/` folders contain values derived from it.

Details per file are in `NOTICE` and `comparisons-cleer-2026-09/auxiliary_data/README.md`.

## Declaration of use of generative AI for this project

See aidecl.yml in the main folder. 

## Energy impact of use of generative AI for this project

According to the methodology of Oviedo et al, the combined sessions used for developing these notebooks over the course of two months required 7.5 kWh of inference energy (central estimate using median; range 0.95–91.2 kWh). As shown in the notebooks themselves, this is an underestimate as agentic sessions are not dominated by output tokens but by input tokens, and this is an assumption that is made in the paper describing the methodology. 
