import pandas as pd

from app.drift.pipeline.drift_pipeline import DriftAnalysisPipeline


def test_pipeline_runs_end_to_end():
    train = pd.DataFrame({"age": [20, 21, 22, 23], "city": ["A", "A", "B", "B"]})
    current = pd.DataFrame({"age": [40, 41, 42, 43], "city": ["C", "C", "D", "D"]})
    result = DriftAnalysisPipeline().run(train, current)
    assert result.overall_drift_score > 0
    assert len(result.features) == 2
    assert result.decision.value in {"monitor", "retrain", "no_action"}
