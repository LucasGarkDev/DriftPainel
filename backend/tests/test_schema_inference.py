import pandas as pd

from app.utils.dataframe_utils import infer_schema


def test_schema_inference_identifies_core_types():
    df = pd.DataFrame(
        {
            "numeric_col": [1.0, 2.0, 3.0],
            "categorical_col": ["A", "B", "A"],
            "boolean_col": [True, False, True],
            "datetime_col": ["2024-01-01", "2024-01-02", "2024-01-03"],
        }
    )
    schema = infer_schema(df)
    detected = {column["name"]: column["inferred_type"] for column in schema["columns"]}
    assert detected["numeric_col"] == "numeric"
    assert detected["categorical_col"] == "categorical"
    assert detected["boolean_col"] == "boolean"
    assert detected["datetime_col"] == "datetime"
