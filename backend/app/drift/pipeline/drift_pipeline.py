import pandas as pd

from app.domain.entities import DriftAnalysisResult
from app.drift.engines.custom_engine import CustomDriftEngine
from app.drift.engines.evidently_engine import EvidentlyDriftEngine


class DriftAnalysisPipeline:
    def run(self, training_df: pd.DataFrame, current_df: pd.DataFrame, engine: str = "custom") -> DriftAnalysisResult:
        if training_df.empty or current_df.empty:
            raise ValueError("Datasets de treino e atual precisam ter dados.")
        selected_engine = EvidentlyDriftEngine() if engine == "evidently" else CustomDriftEngine()
        return selected_engine.analyze(training_df, current_df)
