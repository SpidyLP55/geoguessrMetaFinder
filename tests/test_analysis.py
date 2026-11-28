import numpy as np
import pytest

from metafinder.analysis import evaluate_feature


def test_empty_context_is_not_useful():
    result = evaluate_feature(np.empty((0, 2)), np.array([], dtype=bool))
    assert result["useful"] is False
    assert result["n_context"] == 0
    assert result["n_positive"] == 0


def test_mismatched_labels_raise():
    with pytest.raises(ValueError, match="length mismatch"):
        evaluate_feature([(0, 0), (1, 1)], [True])


def test_bootstrap_is_reproducible():
    coords = [(0, 0), (0, 1), (0, 2), (30, 30), (-30, -30), (40, -40)]
    labels = [True, True, True, False, False, False]
    a = evaluate_feature(coords, labels, min_positive=1, bootstrap_samples=100, seed=9)
    b = evaluate_feature(coords, labels, min_positive=1, bootstrap_samples=100, seed=9)
    assert a == b
    assert a["n_positive"] == 3
    assert a["n_context"] == 6


def test_zero_bootstrap_samples_is_rejected_by_numpy():
    # Keep the API's current behavior explicit until validation is added.
    with pytest.raises(IndexError):
        evaluate_feature([(0, 0), (1, 1)], [True, False], min_positive=1, bootstrap_samples=0)
