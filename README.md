# GeoGuessr Meta Finder

A small, CPU-first Python prototype for exploring geographic clue hypotheses from labeled coordinates. MIT licensed; Python 3.10+.

## Status: prototype

This repository is **not yet an automated meta-discovery pipeline**. The current code contains geographic scoring, a spherical location estimator, a usefulness heuristic, and a synthetic demo. It does not currently load images, call a vision model, import CSV files, persist a database, discover clues, or perform recursive search.

## Install and run

The core package uses NumPy and runs locally. No API key, account, cloud service, paid model, or network access is required.

```bash
python -m venv .venv
# Linux/macOS:
source .venv/bin/activate
# Windows PowerShell:
# .venv\Scripts\Activate.ps1
python -m pip install -e .
python -m metafinder.cli demo
```

Install the test dependency and run tests:

```bash
python -m pip install -e '.[test]'
pytest
```

The demo uses synthetic coordinates only; it is not evidence that the method finds real GeoGuessr metas.

## Free and lawful data use

- Use images you created, have permission to process, or obtained under a license that permits your intended use. Keep the source, license, attribution, and any restrictions with each dataset.
- Do not scrape Google Street View or assume that publicly viewable imagery is reusable. Follow the source site's terms and applicable copyright, database, privacy, and platform rules.
- The software license applies to this code, not to third-party images, model weights, datasets, or APIs.
- The core implementation is offline and free to run after installing its open-source dependencies. Future optional integrations must remain optional; their costs, quotas, licenses, and terms must be disclosed separately.

This is general project guidance, not legal advice. If a dataset's license or terms are unclear, do not include it.

## Method and limitations

The current score is `5000 * exp(-distance_km / 1491.686)`. The feature score is not a calibrated probability. The geographic estimate is an approximate spherical geometric median. The usefulness gate is a heuristic, not a validated measure of player skill or real-world clue strength.

A promising score can arise from sampling bias, duplicate or correlated images, geographic imbalance, or testing many hypotheses. A future discovery pipeline should use held-out rounds, account for sampling and spatial dependence, retain evidence for each clue, and report uncertainty rather than presenting a score as certainty.

## Roadmap

1. Define a documented, license-aware local dataset format and validate inputs.
2. Add a local image/metadata workflow with provenance and duplicate detection.
3. Add optional, swappable vision adapters; no provider should be required for core use.
4. Evaluate candidate clues on held-out data and report calibration, coverage, uncertainty, and failure cases.
5. Add resumable storage and recursive discovery only after the baseline evaluation is trustworthy.

Contributions should include tests and avoid adding mandatory paid services or unlicensed data.
