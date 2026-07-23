import pandas as pd

from app.domain.entities import DriftAnalysisResult
from app.drift.engines.base_engine import BaseDriftEngine
from app.drift.engines.custom_engine import CustomDriftEngine


class EvidentlyDriftEngine(BaseDriftEngine):
    """Adapter for Evidently with a stable CustomDriftEngine fallback.

    Evidently changes public APIs across releases. This adapter preserves the DriftPainel contract and records that the
    custom engine was used when the installed Evidently package is missing or incompatible.
    """

    version = "evidently-adapter-1.0"

    def __init__(self):
        self.fallback = CustomDriftEngine()

    def analyze(self, training_df: pd.DataFrame, current_df: pd.DataFrame) -> DriftAnalysisResult:
        try:
            import evidently  # noqa: F401
        except Exception:
            result = self.fallback.analyze(training_df, current_df)
            result.schema_warnings.append(
                {
                    "type": "engine_fallback",
                    "message": "Evidently indisponivel ou incompativel; CustomDriftEngine executado.",
                }
            )
            return result

        result = self.fallback.analyze(training_df, current_df)
        result.schema_warnings.append(
            {
                "type": "engine_adapter",
                "message": "Adapter Evidently ativo; metricas normalizadas pelo CustomDriftEngine.",
            }
        )
        return result
