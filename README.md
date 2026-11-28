# GeoGuessr Meta Finder

A small, CPU-first Python prototype for exploring geographic clue hypotheses from labeled coordinates. MIT licensed; Python 3.10+.

## Status

This is **not yet an automated meta-discovery pipeline**. Current functionality includes geographic scoring, a spherical location estimator, a usefulness heuristic, a synthetic demo, and a local CSV-to-SQLite metadata importer. It does not inspect images, call a vision model, discover visual clues, or perform recursive search.

## Install

The core package uses NumPy and SQLite from Python's standard library. No API key, account, cloud service, paid model, or network access is required.

```bash
python -m venv .venv
# Linux/macOS:
source .venv/bin/activate
# Windows PowerShell:
# .venv\Scripts\Activate.ps1
python -m pip install -e .
python -m metafinder.cli demo
```

## Import a local CSV

Create a CSV with the required columns `path,lat,lon,source,license`. Optional columns are `image_id,license_url,attribution`.

```csv
image_id,path,lat,lon,source,license,license_url,attribution
sample-001,images/sample.jpg,48.1,11.5,My own photo,CC BY 4.0,https://creativecommons.org/licenses/by/4.0/,Your Name
```

Run:

```bash
metafinder import-csv --csv images.csv --db metas.sqlite
```

The importer validates coordinates and required provenance fields, rejects unknown licenses and duplicate records, and stores metadata in an SQLite `images` table. It does **not** copy, download, open, or analyze image files. Paths are recorded as supplied; keep them relative to a documented dataset root when possible. Each row should identify the image's source and its specific license or rights basis. A license URL is optional but recommended.

Install the test dependency and run tests:

```bash
python -m pip install -e '.[test]'
pytest
```

## Free and lawful data use

- Use images you created, have permission to process, or obtained under a license that permits your intended use. Keep source, license, attribution, and restrictions with each dataset.
- Do not scrape Google Street View or assume that publicly viewable imagery is reusable. Follow source-site terms and applicable copyright, database, privacy, and platform rules.
- The software license applies to this code, not to third-party images, model weights, datasets, or APIs.
- The core runs locally and is free to use after installing its open-source dependency. Any future optional integration must remain optional, with its costs, quotas, licenses, and terms disclosed.

This is general project guidance, not legal advice. If a dataset's license or terms are unclear, do not include it.

## Method and limitations

The current score is `5000 * exp(-distance_km / 1491.686)`. The feature score is not a calibrated probability. The geographic estimate is an approximate spherical geometric median. The usefulness gate is a heuristic, not a validated measure of player skill or real-world clue strength.

A promising score can arise from sampling bias, duplicate or correlated images, geographic imbalance, or testing many hypotheses. A future discovery pipeline should use held-out rounds, account for sampling and spatial dependence, retain evidence for each clue, and report uncertainty rather than presenting a score as certainty.

## Roadmap

1. Add dataset manifests and provenance-aware deduplication.
2. Build an image-loading workflow for permitted local datasets.
3. Add optional, swappable vision adapters; no provider should be required for core use.
4. Evaluate candidate clues on held-out data and report calibration, coverage, uncertainty, and failure cases.
5. Add resumable storage and recursive discovery only after baseline evaluation is trustworthy.

Contributions should include tests and avoid mandatory paid services or unlicensed data.
