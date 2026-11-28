import argparse
import numpy as np

from .analysis import evaluate_feature
from .dataset import import_csv


def main():
    parser = argparse.ArgumentParser(prog="metafinder")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("demo", help="run a deterministic synthetic scoring demo")
    importer = sub.add_parser("import-csv", help="validate and import local metadata into SQLite")
    importer.add_argument("--csv", required=True, help="input CSV with provenance columns")
    importer.add_argument("--db", required=True, help="SQLite database path")

    args = parser.parse_args()
    if args.cmd == "demo":
        rng = np.random.default_rng(7)
        coords = np.c_[rng.uniform(-50, 50, 500), rng.uniform(-180, 180, 500)]
        positive = np.abs(coords[:, 1]) < 20
        print(evaluate_feature(
            coords, positive, min_positive=20, min_delta=100,
            min_mean_score=100, bootstrap_samples=250,
        ))
    elif args.cmd == "import-csv":
        count = import_csv(args.csv, args.db)
        print(f"Imported {count} records into {args.db}")


if __name__ == "__main__":
    main()
