from enum import Enum


class StringEnum(str, Enum):
    def __str__(self) -> str:
        return self.value


class DatasetRole(StringEnum):
    TRAINING = "training"
    CURRENT = "current"


class DriftRunStatus(StringEnum):
    PENDING = "pending"
    RUNNING = "running"
    SUCCESS = "success"
    FAILED = "failed"


class DriftDecision(StringEnum):
    NO_ACTION = "no_action"
    MONITOR = "monitor"
    RETRAIN = "retrain"


class FeatureType(StringEnum):
    NUMERIC = "numeric"
    CATEGORICAL = "categorical"
    BOOLEAN = "boolean"
    DATETIME = "datetime"
    UNKNOWN = "unknown"


class SeverityLabel(StringEnum):
    NONE = "none"
    LOW = "low"
    MODERATE = "moderate"
    HIGH = "high"
    SEVERE = "severe"


class AlertSeverity(StringEnum):
    INFO = "info"
    WARNING = "warning"
    CRITICAL = "critical"


class ReportType(StringEnum):
    HTML = "html"
    MARKDOWN = "markdown"
    JSON = "json"
