import numpy as np
from .geo import haversine_km, score, spherical_geometric_median


def evaluate_feature(
    coords,
    positive,
    min_positive=30,
    min_prevalence=.01,
    max_prevalence=.60,
    min_delta=300,
    min_mean_score=1500,
    bootstrap_samples=1000,
    seed=42,
):
    coords = np.asarray(coords, dtype=float)
    mask = np.asarray(positive, dtype=bool)

    if coords.ndim != 2 or coords.shape[1] != 2:
        raise ValueError("coords must be an Nx2 array of latitude/longitude")
    if len(coords) != len(mask):
        raise ValueError("coords and labels length mismatch")
    if not np.isfinite(coords).all():
        raise ValueError("coords must contain only finite values")
    if np.any(np.abs(coords[:, 0]) > 90) or np.any(np.abs(coords[:, 1]) > 180):
        raise ValueError("latitude must be in [-90, 90] and longitude in [-180, 180]")
    if not isinstance(bootstrap_samples, (int, np.integer)) or bootstrap_samples < 1:
        raise ValueError("bootstrap_samples must be a positive integer")

    pos = coords[mask]
    n = len(pos)
    prevalence = n / len(coords) if len(coords) else 0
    out = {"n_context": len(coords), "n_positive": n, "prevalence": prevalence, "useful": False}
    if n == 0 or not len(coords):
        return out

    guess = spherical_geometric_median(pos)
    base = spherical_geometric_median(coords)
    ps = np.array([score(haversine_km(c, guess)) for c in pos])
    bs = np.array([score(haversine_km(c, base)) for c in pos])
    delta = ps - bs
    dist = np.array([haversine_km(c, guess) for c in pos])
    rng = np.random.default_rng(seed)
    boot = np.array([delta[rng.integers(0, n, n)].mean() for _ in range(bootstrap_samples)])
    lo, hi = np.quantile(boot, [.025, .975])
    mean = float(ps.mean())
    d = float(delta.mean())
    out.update(
        guess_lat=guess[0],
        guess_lon=guess[1],
        median_dist_km=float(np.median(dist)),
        iqr_dist_km=float(np.percentile(dist, 75) - np.percentile(dist, 25)),
        mean_score=mean,
        baseline_mean_score=float(bs.mean()),
        delta_score=d,
        delta_ci_low=float(lo),
        delta_ci_high=float(hi),
        expected_gain=prevalence * d,
    )
    out["useful"] = (
        n >= min_positive
        and min_prevalence <= prevalence <= max_prevalence
        and d >= min_delta
        and mean >= min_mean_score
        and lo > 0
    )
    return out
