import warnings
from typing import Any

import numpy as np
import pandas as pd

from app.domain.enums import FeatureType
from app.utils.datetime_utils import isoformat


def read_dataset(path: str) -> pd.DataFrame:
    if path.lower().endswith(".parquet"):
        return pd.read_parquet(path)
    return pd.read_csv(path)


def infer_feature_type(series: pd.Series) -> FeatureType:
    clean = series.dropna()
    if clean.empty:
        return FeatureType.UNKNOWN
    if pd.api.types.is_bool_dtype(series):
        return FeatureType.BOOLEAN
    if pd.api.types.is_numeric_dtype(series):
        unique = set(clean.unique().tolist())
        if unique.issubset({0, 1, True, False}) and clean.nunique() <= 2:
            return FeatureType.BOOLEAN
        return FeatureType.NUMERIC
    if pd.api.types.is_datetime64_any_dtype(series):
        return FeatureType.DATETIME
    if clean.nunique() <= 2:
        lowered = {str(value).strip().lower() for value in clean.unique()}
        if lowered.issubset({"true", "false", "0", "1", "yes", "no", "sim", "nao"}):
            return FeatureType.BOOLEAN
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", UserWarning)
        parsed = pd.to_datetime(clean, errors="coerce", utc=True)
    if len(parsed) > 0 and float(parsed.notna().mean()) >= 0.8:
        return FeatureType.DATETIME
    return FeatureType.CATEGORICAL


def coerce_series(series: pd.Series, feature_type: FeatureType) -> pd.Series:
    if feature_type == FeatureType.NUMERIC:
        return pd.to_numeric(series, errors="coerce")
    if feature_type == FeatureType.DATETIME:
        return pd.to_datetime(series, errors="coerce", utc=True)
    if feature_type == FeatureType.BOOLEAN:
        return series.map(_to_bool)
    return series.astype("object")


def _to_bool(value: Any) -> bool | None:
    if pd.isna(value):
        return None
    if isinstance(value, bool):
        return value
    text = str(value).strip().lower()
    if text in {"true", "1", "yes", "sim"}:
        return True
    if text in {"false", "0", "no", "nao"}:
        return False
    return None


def infer_schema(df: pd.DataFrame) -> dict[str, Any]:
    columns = []
    for name in df.columns:
        series = df[name]
        feature_type = infer_feature_type(series)
        examples = [str(value) for value in series.dropna().head(5).tolist()]
        columns.append(
            {
                "name": str(name),
                "inferred_type": feature_type.value,
                "pandas_dtype": str(series.dtype),
                "missing_rate": float(series.isna().mean()) if len(series) else 0.0,
                "cardinality": int(series.nunique(dropna=True)),
                "unique_count": int(series.nunique(dropna=True)),
                "examples": examples,
            }
        )
    return {"row_count": int(len(df)), "column_count": int(len(df.columns)), "columns": columns}


def profile_dataframe(df: pd.DataFrame) -> dict[str, Any]:
    column_profiles: dict[str, Any] = {}
    for name in df.columns:
        series = df[name]
        feature_type = infer_feature_type(series)
        coerced = coerce_series(series, feature_type)
        if feature_type == FeatureType.NUMERIC:
            column_profiles[str(name)] = _numeric_profile(coerced)
        elif feature_type == FeatureType.BOOLEAN:
            column_profiles[str(name)] = _boolean_profile(coerced)
        elif feature_type == FeatureType.DATETIME:
            column_profiles[str(name)] = _datetime_profile(coerced)
        else:
            column_profiles[str(name)] = _categorical_profile(series)
        column_profiles[str(name)]["feature_type"] = feature_type.value
    return {"rows": int(len(df)), "columns": int(len(df.columns)), "column_profiles": column_profiles}


def _numeric_profile(series: pd.Series) -> dict[str, Any]:
    clean = series.dropna().astype(float)
    if clean.empty:
        return {"missing_rate": 1.0, "min": None, "max": None, "mean": None, "median": None, "std": None}
    q1 = clean.quantile(0.25)
    q3 = clean.quantile(0.75)
    iqr = q3 - q1
    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr
    outlier_rate = float(((clean < lower) | (clean > upper)).mean()) if iqr > 0 else 0.0
    return {
        "missing_rate": float(series.isna().mean()),
        "min": _json_number(clean.min()),
        "max": _json_number(clean.max()),
        "mean": _json_number(clean.mean()),
        "median": _json_number(clean.median()),
        "std": _json_number(clean.std(ddof=0)),
        "quantiles": {
            "p25": _json_number(q1),
            "p50": _json_number(clean.quantile(0.5)),
            "p75": _json_number(q3),
            "p95": _json_number(clean.quantile(0.95)),
        },
        "outlier_rate": outlier_rate,
    }


def _categorical_profile(series: pd.Series) -> dict[str, Any]:
    counts = series.dropna().astype(str).value_counts().head(10)
    total = max(int(series.dropna().shape[0]), 1)
    return {
        "missing_rate": float(series.isna().mean()) if len(series) else 0.0,
        "cardinality": int(series.nunique(dropna=True)),
        "top_categories": [
            {"value": str(index), "count": int(count), "frequency": float(count / total)}
            for index, count in counts.items()
        ],
    }


def _boolean_profile(series: pd.Series) -> dict[str, Any]:
    clean = series.dropna()
    total = max(int(clean.shape[0]), 1)
    true_count = int((clean == True).sum())  # noqa: E712
    false_count = int((clean == False).sum())  # noqa: E712
    return {
        "missing_rate": float(series.isna().mean()) if len(series) else 0.0,
        "true_count": true_count,
        "false_count": false_count,
        "true_rate": float(true_count / total),
        "false_rate": float(false_count / total),
    }


def _datetime_profile(series: pd.Series) -> dict[str, Any]:
    clean = series.dropna()
    if clean.empty:
        return {"missing_rate": 1.0, "min_date": None, "max_date": None}
    return {
        "missing_rate": float(series.isna().mean()) if len(series) else 0.0,
        "min_date": isoformat(clean.min()),
        "max_date": isoformat(clean.max()),
    }


def summarize_series(series: pd.Series, feature_type: FeatureType) -> dict[str, Any]:
    coerced = coerce_series(series, feature_type)
    if feature_type == FeatureType.NUMERIC:
        return _numeric_profile(coerced)
    if feature_type == FeatureType.BOOLEAN:
        return _boolean_profile(coerced)
    if feature_type == FeatureType.DATETIME:
        return _datetime_profile(coerced)
    return _categorical_profile(series)


def _json_number(value) -> float | None:
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None
    if np.isnan(number) or np.isinf(number):
        return None
    return number
