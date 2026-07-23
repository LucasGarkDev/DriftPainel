from abc import ABC, abstractmethod

import pandas as pd

from app.domain.entities import FeatureDrift


class BaseDriftDetector(ABC):
    @abstractmethod
    def detect(self, feature_name: str, train: pd.Series, current: pd.Series) -> FeatureDrift:
        raise NotImplementedError
