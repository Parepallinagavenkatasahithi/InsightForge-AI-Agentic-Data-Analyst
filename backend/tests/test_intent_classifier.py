from app.agents.intent_classifier import classify_intent


def test_intent_classifier_routes_core_intents():
    assert classify_intent("Detect outliers in sales")["intent"] == "anomaly_detection"
    assert classify_intent("Forecast revenue next 6 months")["intent"] == "forecasting"
    assert classify_intent("Check missing values and quality")["intent"] == "data_quality"
    assert classify_intent("Write SQL query")["intent"] == "sql_query"
