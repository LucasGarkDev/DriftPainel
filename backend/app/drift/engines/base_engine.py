from abc import ABC, abstractmethod

import pandas as pd

from app.domain.entities import DriftAnalysisResult


class BaseDriftEngine(ABC):
    @abstractmethod
    def analyze(self, training_df: pd.DataFrame, current_df: pd.DataFrame) -> DriftAnalysisResult:
        raise NotImplementedError
