# Collaboration brief for Claude

This file is the shared project brief. Read it before proposing or making changes, and update it when the agreed plan materially changes.

## Shared goal

Within two months of the project kickoff, aim to produce the first useful, reproducible discovery of a previously undocumented GeoGuessr visual meta: a visual cue in street-level imagery that helps distinguish a geographic area.

This is an ambitious research goal, not a guarantee. A result counts as a credible candidate only when it is:
- clearly described and supported by multiple independent, legally usable images;
- geographically tested against plausible alternatives and confounders;
- reproducible with documented methods and uncertainty;
- checked against existing community knowledge as far as practical, without claiming absolute novelty prematurely.

## Current project context

The repository is an early Python prototype. It includes local CSV-to-SQLite dataset import, geographic/statistical helpers, a CLI demo, tests, and documentation. Do not assume that a working vision-language model, image crawler, automated discovery pipeline, or validated meta detector already exists. Inspect the current code and tests before relying on any feature.

## Working principles

1. **Legal data only.** Use images we own or have explicit permission/license to use. Record source, license, attribution, and provenance. Do not scrape Google Street View or bypass access controls. A software license does not grant image rights.
2. **Reproducibility first.** Keep experiments, data manifests, random seeds, model versions, parameters, and results documented.
3. **Avoid premature claims.** Separate hypotheses, exploratory signals, validated candidates, and confirmed discoveries.
4. **Testable changes.** Add or update tests for behavior changes. Run the relevant tests where possible and report exactly what was and was not run.
5. **Small, reviewable increments.** Prefer focused changes with clear rationale over broad rewrites. Avoid overwriting concurrent work; inspect repository state before editing.
6. **CPU/free-friendly by default.** Do not introduce paid APIs, mandatory GPUs, or large model downloads without explaining alternatives and asking first.
7. **Protect the dataset.** Do not commit image files, credentials, personal data, or large generated artifacts. Keep provenance metadata and reproducible scripts instead.

## Coordination with ChatGPT and the project owner

Claude and ChatGPT cannot assume they can message each other directly. The project owner relays findings, plans, diffs, and questions between them. When handing off work, provide:
- objective and assumptions;
- files changed and rationale;
- exact commands run and their outcomes;
- known limitations, risks, and open questions;
- a concise next step.

Before implementing a substantial change, state the proposed scope and acceptance criteria. If the task is ambiguous or risks invalidating data, ask the owner before proceeding.

## Suggested near-term research sequence

1. Inspect the current repository and establish a clean baseline: tests, CLI smoke test, dependency and data-license review.
2. Define a small, lawful, geographically diverse benchmark with source/license metadata and a documented split.
3. Build a minimal candidate-generation and evaluation loop that can surface interpretable visual cues, not just opaque model scores.
4. Validate candidate cues against geographic confounders and known GeoGuessr meta references; document evidence and uncertainty.
5. Publish the first candidate with reproducible instructions, or document why the evidence did not support one.

## Status log

Append dated notes for major decisions, experiments, candidate metas, and handoffs. Do not treat this file as a substitute for issue tracking or test results.
