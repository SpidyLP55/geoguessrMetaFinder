"""Local CSV-to-SQLite import with per-record provenance metadata."""
import csv
import hashlib
import math
import sqlite3
from pathlib import Path
from urllib.parse import urlparse

REQUIRED_COLUMNS = {"path", "lat", "lon", "source", "license"}
OPTIONAL_COLUMNS = {"image_id", "attribution", "license_url"}
ALL_COLUMNS = REQUIRED_COLUMNS | OPTIONAL_COLUMNS


def _nonempty(row, key, line):
    value = (row.get(key) or "").strip()
    if not value:
        raise ValueError(f"CSV line {line}: '{key}' must not be empty")
    return value


def _valid_url(value, key, line):
    if not value:
        return None
    parsed = urlparse(value)
    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        raise ValueError(f"CSV line {line}: '{key}' must be an http(s) URL")
    return value


def _schema(conn):
    conn.execute("""
        CREATE TABLE IF NOT EXISTS images (
            image_id TEXT PRIMARY KEY,
            path TEXT NOT NULL UNIQUE,
            lat REAL NOT NULL CHECK(lat BETWEEN -90 AND 90),
            lon REAL NOT NULL CHECK(lon BETWEEN -180 AND 180),
            source TEXT NOT NULL,
            license TEXT NOT NULL,
            license_url TEXT,
            attribution TEXT
        )
    """)


def import_csv(csv_path, db_path):
    """Validate a provenance-aware CSV and atomically import its rows.

    Required columns: path, lat, lon, source, license.
    Optional columns: image_id, license_url, attribution.
    Image files are not copied, downloaded, or opened.
    """
    csv_path = Path(csv_path)
    db_path = Path(db_path)
    with csv_path.open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if not reader.fieldnames:
            raise ValueError("CSV is empty or has no header")
        fields = {name.strip() for name in reader.fieldnames if name}
        missing = REQUIRED_COLUMNS - fields
        unknown = fields - ALL_COLUMNS
        if missing:
            raise ValueError(f"CSV missing required columns: {', '.join(sorted(missing))}")
        if unknown:
            raise ValueError(f"Unknown CSV columns: {', '.join(sorted(unknown))}")

        rows = []
        seen_ids, seen_paths = set(), set()
        for line, raw in enumerate(reader, start=2):
            row = {(key or "").strip(): value for key, value in raw.items()}
            path = _nonempty(row, "path", line)
            source = _nonempty(row, "source", line)
            license_name = _nonempty(row, "license", line)
            if license_name.lower() in {"unknown", "none", "n/a", "na"}:
                raise ValueError(f"CSV line {line}: provide a specific license or rights basis")
            try:
                lat, lon = float(row["lat"]), float(row["lon"])
            except (TypeError, ValueError):
                raise ValueError(f"CSV line {line}: lat and lon must be numbers") from None
            if not math.isfinite(lat) or not -90 <= lat <= 90:
                raise ValueError(f"CSV line {line}: latitude must be finite and in [-90, 90]")
            if not math.isfinite(lon) or not -180 <= lon <= 180:
                raise ValueError(f"CSV line {line}: longitude must be finite and in [-180, 180]")

            image_id = (row.get("image_id") or "").strip()
            if not image_id:
                image_id = hashlib.sha256(path.encode("utf-8")).hexdigest()
            if image_id in seen_ids:
                raise ValueError(f"CSV line {line}: duplicate image_id '{image_id}'")
            if path in seen_paths:
                raise ValueError(f"CSV line {line}: duplicate path '{path}'")
            seen_ids.add(image_id)
            seen_paths.add(path)
            rows.append((
                image_id, path, lat, lon, source, license_name,
                _valid_url((row.get("license_url") or "").strip(), "license_url", line),
                (row.get("attribution") or "").strip() or None,
            ))

    with sqlite3.connect(db_path) as conn:
        _schema(conn)
        try:
            conn.executemany("""
                INSERT INTO images
                (image_id, path, lat, lon, source, license, license_url, attribution)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, rows)
        except sqlite3.IntegrityError as exc:
            raise ValueError(f"Import conflicts with existing database records: {exc}") from exc
    return len(rows)
