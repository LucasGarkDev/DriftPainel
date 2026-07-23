import pandas as pd

from app.utils.dataframe_utils import infer_schema, profile_dataframe


class ProfilingService:
    def infer_schema(self, df: pd.DataFrame) -> dict:
        return infer_schema(df)

    def profile(self, df: pd.DataFrame) -> dict:
        return profile_dataframe(df)
