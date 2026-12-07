# Collective use: energy and CO2e of 2026 GPT models

`gpt2026_collective_energy_co2e.ipynb` turns the per-task energy estimates of
`gpt2026_three_methods_office_tasks.ipynb` into the energy use and greenhouse-gas emissions of a group of users
(a department, a university, a company) over several months.

It recomputes nothing: it reads the first notebook's output file `results/gpt2026_mean_results.csv`, so every number
traces back to the methods, checks and caveats documented there.

## How to run

1. Put the notebook in the same folder as `gpt2026_three_methods_office_tasks.ipynb` (it uses that folder's
   `results/` and `auxiliary_data/`).
2. Run `gpt2026_three_methods_office_tasks.ipynb` once from top to bottom. It writes
   `results/gpt2026_mean_results.csv`.
3. Edit the inputs in section 3.3 of `gpt2026_collective_energy_co2e.ipynb` and run it from top to bottom.

If the results file is missing, or comes from an older version of the first notebook, the notebook stops and says so.
If you change anything in the first notebook, re-run it before this one.

Requirements: Python 3 with numpy, pandas, matplotlib and IPython (all already needed by the first notebook).

## What the notebook gives

| Section | Content |
|---|---|
| 1 | Energy per task with Joule/Oviedo et al. (Joule 2026) as the central value (mean) and its 5-95% band, as a figure and a table, without and with reasoning |
| 2 | The central values with the systematic uncertainty from the choice of method: the range of the means of CLEER, EcoLogits and Joule/Oviedo with the input fixed at 500 tokens, as factors below and above the central value |
| 3 | The total energy of collective use from your inputs, for each group of users and summed, with the uncertainties that survive aggregation, by month and by task |
| 4 | The CO2e of that energy with the UK Government (DESNZ/DEFRA) 2026 conversion factors |

## Inputs you change (section 3.3)

`N_MONTHS` (mock value 12) and `USER_GROUPS`, a dictionary with one entry per group of users. The mock inputs have two
groups, which are added up in the total and also shown separately in every table and figure:

* **chat users** (mock: 15,000 per month), who work in a chat window: drafting, document summaries, long-form
  summaries, long reports;
* **integrated users** (mock: 5,000 per month), who use an assistant built into their applications (for example
  Microsoft 365 Copilot): email search, drafting, meeting minutes, document summaries and agentic coding sessions.

Each group has its own:

| Key | Meaning |
|---|---|
| `users_per_month` | active users per month: one number, or a list with one number per month |
| `working_days_per_month` | days per month on which the tasks are done (21 working days; 30 for every day) |
| `tasks_per_user_per_day` | for each task, (number without reasoning, number with reasoning) per user per day; fractions allowed (0.2 = once a week); tasks the group does not do can be left out |

To add a group (for example a pilot of power users), copy one entry and give it a new name.

Two further choices are set at the top of the notebook and in section 2:

* `MODEL` (default `GPT-5.4`) and `CENTRAL_METHOD` (default `Joule/Oviedo`; `Joule/Oviedo, no input` leaves out the
  extrapolation to long inputs). Joule/Oviedo covers only models above 200B parameters.
* `EXCLUDE_CLEER_WITH_REASONING` (default `True`, because CLEER cannot switch reasoning on) and
  `INCLUDE_AGENTIC_SENSITIVITY` (default `False`; adds the first notebook's cache-aware agentic checks to the range).

The tasks are the seven workloads of the first notebook: email search, email drafting, meeting minutes, document
summary, long-form summary, long report and an agentic coding session.

## How the uncertainties are treated

* **Central value**: total = number of tasks of each kind x mean energy of that kind of task, added over the groups.
  The energy per task is the same for every group; groups differ only in what and how much they do. Means are used
  because they are what add up to totals.
* The uncertainties below are given for the combined total, because the same data centres, servers and methods serve
  all groups.
* **Variation between individual requests** (most of the 5-95% band per task) averages out over many requests; the
  notebook prints its residual size, which is negligible for realistic numbers of users.
* **Systematic uncertainties that do not average out** are reported next to the central value, not combined with it:
  1. the **method range**: each method's total with that method's means for every task (computed separately for the
     reasoning-off and reasoning-on tasks), lowest to highest;
  2. the **infrastructure band** of Joule/Oviedo: PUE (90% range 1.05-1.40) and server power (0.4-0.9 of maximum),
     common to all requests, combined as independent log-normals;
  3. the **boundary choice**: the paper's fleet factor 1.31 instead of this project's 1.15 (+14%), shown separately.

## CO2e factors (section 4)

UK Government GHG conversion factors 2026 (DESNZ, published 11 June 2026), UK electricity, kg CO2e per kWh:
generation 0.13096 (Scope 2, the headline), transmission and distribution losses 0.01299, well-to-tank 0.03682 and
0.00359 (Scope 3). The notebook shows Scope 2, electricity consumed (generation + losses) and the full life cycle, for all users
and for each group.
Source: https://www.gov.uk/government/collections/government-conversion-factors-for-company-reporting

The DEFRA factor describes the UK grid. It is the right choice for UK reporting, but the models are served from data
centres elsewhere, mostly in the United States; for comparison the notebook also shows the carbon intensity of the
scenario documented by CLEER (640 g CO2e/kWh, behind-the-meter gas), read from `auxiliary_data/meta.json` if present.

## Outputs

Written to `results/` (ignored by git, like the first notebook's outputs):

* `collective_1_per_task_central.png`, `collective_1_per_task_central.csv`: section 1
* `collective_2_method_systematic.png`, `collective_2_method_systematic.csv`: section 2
* `collective_3_energy.png`, `collective_3_tasks.csv`, `collective_3_groups.csv`, `collective_3_energy_summary.csv`: section 3
* `collective_4_co2e.csv`: section 4

## Limitations

* The numbers are only as good as the per-task estimates of the first notebook: see its limitations, in particular the
  token budgets per task and the extrapolation of Joule/Oviedo to long inputs.
* Each task is one model call in the first notebook. Assistants that make several calls per request (for example
  search, then answer, then check) use more energy.
* Indexing (building the search index over a mailbox or document store) and training are not included.
* For agentic work the method range is wide (a factor of about 7 with the mock inputs), mostly because the methods
  count the long, mostly cached context differently: quote the range, not only the central value.

## References

* F. Oviedo et al., "Energy use of AI inference, efficiency pathways, and test-time scaling", Joule (2026),
  doi:10.1016/j.joule.2026.102430; arXiv:2509.20241; code: https://github.com/microsoft/aienergy_simulation
* Sustainable AI Group, CLEER dataset, release 1.1.0 (CC BY-NC 4.0)
* mlco2/ecologits, v0.11.2 (MPL-2.0)
* UK Government, Greenhouse gas reporting: conversion factors 2026 (DESNZ)
