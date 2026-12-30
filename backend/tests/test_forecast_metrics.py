from app.tools.forecast_metrics import compute_forecast_metrics


def test_forecast_metrics_values():
    m = compute_forecast_metrics([100, 200, 300], [110, 190, 300])
    assert m["mae"] == round(20 / 3, 3)
    assert m["rmse"] > m["mae"]
    assert m["mape"] == 5.0
