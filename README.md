# GeoGuessr Meta Finder

CPU-first Python toolkit for evaluating street-level geographic clues. MIT licensed; Python 3.10+.

## Quick start
```bash
python -m venv .venv
source .venv/bin/activate
pip install -e '.[test]'
pytest
metafinder demo
```

The deterministic demo is offline and synthetic. `metafinder run --csv images.csv --db metas.sqlite` validates/imports records with columns `path,lat,lon` (optional `id`); it does not run discovery. Use datasets only where processing is permitted. Do not scrape Google Street View. Image rights are separate from this code's MIT license.

Optional integrations: `pip install -e '.[vision,gemini]'`. Gemini requires `GEMINI_API_KEY`; quotas, availability and terms depend on the provider/account. CLIP runs on CPU but downloads weights on first use.

## Current scope
The package provides geographic scoring, bootstrap intervals, a usefulness gate, SQLite schema, CSV import, synthetic demo, and optional Gemini/CLIP adapters. Recursive traversal, persistent embedding cache, semantic deduplication, per-cell distributions, example ranking, resumable rate-limit handling, and real-round validation are not implemented. This is a prototype, not a complete automated discovery system.

Scores use `5000 * exp(-distance_km / 1491.686)`. The feature score is a CLIP-derived sigmoid contrast, not a calibrated probability. The geographic estimate is an approximate spherical geometric median. Level 1–4 is a heuristic, not validated player-skill measurement. Multiple testing can produce false discoveries; validate on held-out rounds.
