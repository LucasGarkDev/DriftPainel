from app.domain.enums import FeatureType
from app.drift.detectors.base_detector import BaseDriftDetector
from app.drift.detectors.boolean_detector import BooleanDriftDetector
from app.drift.detectors.categorical_detector import CategoricalDriftDetector
from app.drift.detectors.datetime_detector import DatetimeDriftDetector
from app.drift.detectors.numeric_detector import NumericDriftDetector


class DetectorFactory:
    def __init__(self, significance_level: float = 0.05):
        self.significance_level = significance_level

    def get_detector(self, feature_type: FeatureType) -> BaseDriftDetector:
        if feature_type == FeatureType.NUMERIC:
            return NumericDriftDetector(self.significance_level)
        if feature_type == FeatureType.BOOLEAN:
            return BooleanDriftDetector(self.significance_level)
        if feature_type == FeatureType.DATETIME:
            return DatetimeDriftDetector(self.significance_level)
        return CategoricalDriftDetector(self.significance_level)
