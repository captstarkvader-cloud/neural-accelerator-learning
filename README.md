# Neural Accelerator Learning

A practical, open learning path from tensor math to accelerator architecture. The main study targets are **ViM-Q** and **RedMulE**. Follow the [six-to-eight-hour 15-day intensive roadmap](MASTER.md#15-day-intensive-calendar-6-8-hours-daily), work through small reference-model assignments, then inspect published accelerator implementations. Core daily work is distinguished from optional deeper study.

## Progress dashboard

[Open the interactive learning portal](https://captstarkvader-cloud.github.io/neural-accelerator-learning/) · [Browse the repository](https://github.com/captstarkvader-cloud/neural-accelerator-learning)

| Status | Current record |
|---|---|
| Completed days | 0 / 15 |
| Current day | Day 1 — not started |
| Overall completion | 0% |
| Assessment results | None yet |
| Next activity | Start Day 1 when explicitly requested |

Use [daily checklist](PROGRESS.md) for the human-readable record and [learning state](LEARNING_STATE.json) for the persistent machine-readable status. Update both after each completed session; see [session instructions](AGENTS.md). Keep sensitive notes outside this public repository.

## Start here

1. [Open the 15-day roadmap](MASTER.md)
2. [Mark daily progress](PROGRESS.md)
3. [Set up the workstation environment](ENVIRONMENT.md)

## Study tracks

- [ViM-Q architecture](architectures/vim-q/README.md) — selective state-space computation, recurrent state storage, coefficient delivery and source dissection.
- [RedMulE architecture](architectures/redmule/README.md) — floating-point matrix operations, conversion, buffers and dependent GEMMs.
- [Reading list](READING_LIST.md), [video library](VIDEOS.md), [glossary](GLOSSARY.md) and the [advanced Mamba-2 reading](MASTER.md#advanced-mamba-reading)

The [topic guides](topics/) connect mathematics to hardware. [Project specifications](projects/) describe reference models and future RTL assignments. They contain requirements and checks, not completed solutions.

## Working method

Predict shapes, arithmetic and bottlenecks before running a model. Keep reference behavior, independent designs and measurements reproducible. Record what failed as well as what worked. See [paper](PAPER_TEMPLATE.md) and [experiment](EXPERIMENT_TEMPLATE.md) note templates.

## Materials and attribution

Six offline textbook extracts come from *Dive into Deep Learning* under [CC BY-SA 4.0](library/LICENSE). Source revisions and URLs are in [library/sources.txt](library/sources.txt). Research papers and public source repositories are linked in the guides. Check each upstream project's license before reusing code. No upstream RTL is included here.

## Contributions

Learner notes and corrections to public links are welcome. Keep credentials, private research, employer material, model weights and generated datasets out of this repository. Preserve the source and license for any added educational material.
