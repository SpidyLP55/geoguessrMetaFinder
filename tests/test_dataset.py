import csv
import sqlite3

import pytest

from metafinder.dataset import import_csv


FIELDS = ["image_id", "path", "lat", "lon", "source", "license", "license_url", "attribution"]


def write_csv(path, rows, fields=FIELDS):
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def sample(**overrides):
    row = {
        "image_id": "img-1",
        "path": "images/sample.jpg",
        "lat": "48.1",
        "lon": "11.5",
        "source": "User-created sample",
        "license": "CC BY 4.0",
        "license_url": "https://creativecommons.org/licenses/by/4.0/",
        "attribution": "Example author",
    }
    row.update(overrides)
    return row


def test_import_persists_coordinates_and_provenance(tmp_path):
    source = tmp_path / "input.csv"
    database = tmp_path / "records.sqlite"
    write_csv(source, [sample()])

    assert import_csv(source, database) == 1
    with sqlite3.connect(database) as conn:
        row = conn.execute(
            "SELECT image_id, path, lat, lon, source, license, license_url, attribution FROM images"
        ).fetchone()
    assert row == (
        "img-1", "images/sample.jpg", 48.1, 11.5, "User-created sample",
        "CC BY 4.0", "https://creativecommons.org/licenses/by/4.0/", "Example author",
    )


def test_license_and_source_are_required(tmp_path):
    source = tmp_path / "input.csv"
    write_csv(source, [sample(license="")])
    with pytest.raises(ValueError, match="license.*empty"):
        import_csv(source, tmp_path / "records.sqlite")


def test_unknown_license_is_rejected(tmp_path):
    source = tmp_path / "input.csv"
    write_csv(source, [sample(license="unknown")])
    with pytest.raises(ValueError, match="specific license"):
        import_csv(source, tmp_path / "records.sqlite")


@pytest.mark.parametrize("lat,lon", [("91", "0"), ("0", "181"), ("nan", "0")])
def test_invalid_coordinates_are_rejected(tmp_path, lat, lon):
    source = tmp_path / "input.csv"
    write_csv(source, [sample(lat=lat, lon=lon)])
    with pytest.raises(ValueError, match="latitude|longitude"):
        import_csv(source, tmp_path / "records.sqlite")


def test_duplicate_ids_in_file_are_rejected_before_import(tmp_path):
    source = tmp_path / "input.csv"
    write_csv(source, [sample(), sample(path="images/other.jpg")])
    with pytest.raises(ValueError, match="duplicate image_id"):
        import_csv(source, tmp_path / "records.sqlite")
    assert not (tmp_path / "records.sqlite").exists()


def test_import_conflict_does_not_partially_insert(tmp_path):
    source = tmp_path / "input.csv"
    database = tmp_path / "records.sqlite"
    write_csv(source, [sample()])
    import_csv(source, database)
    write_csv(source, [sample(image_id="img-2", path="images/second.jpg"), sample()])
    with pytest.raises(ValueError, match="conflicts with existing"):
        import_csv(source, database)
    with sqlite3.connect(database) as conn:
        assert conn.execute("SELECT COUNT(*) FROM images").fetchone()[0] == 1
