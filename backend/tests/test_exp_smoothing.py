import pytest
from app.tools.exp_smoothing import simple_exponential_smoothing


def test_exponential_smoothing():
    res = simple_exponential_smoothing([100, 120, 110], alpha=0.5, periods=2)
    assert len(res["fitted"]) == 3
    assert res["forecast"] == [res["fitted"][-1]] * 2
    with pytest.raises(ValueError, match="alpha"):
        simple_exponential_smoothing([1, 2], alpha=1.5)
