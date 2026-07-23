from datetime import datetime
from typing import Any


def build_json_report(
    project,
    training_dataset,
    current_dataset,
    drift_run,
    features,
    alerts,
) -> dict[str, Any]:
    return {
        "title": "DriftPainel Drift Report",
        "generated_at": datetime.utcnow().isoformat(),
        "project": {
            "id": project.id,
            "name": project.name,
            "description": project.description,
        },
        "dataset_comparison": {
            "training_dataset": {
                "id": training_dataset.id,
                "filename": training_dataset.filename,
                "rows": training_dataset.row_count,
                "columns": training_dataset.column_count,
            },
            "current_dataset": {
                "id": current_dataset.id,
                "filename": current_dataset.filename,
                "rows": current_dataset.row_count,
                "columns": current_dataset.column_count,
            },
        },
        "overall_drift": {
            "score": drift_run.overall_drift_score,
            "decision": drift_run.decision,
            "features_with_drift": sum(1 for feature in features if feature.drift_detected),
        },
        "feature_ranking": [
            {
                "feature_name": feature.feature_name,
                "feature_type": feature.feature_type,
                "drift_detected": feature.drift_detected,
                "severity_score": feature.severity_score,
                "severity_label": feature.severity_label,
                "statistical_test": feature.statistical_test,
                "p_value": feature.p_value,
                "distance_metric": feature.distance_metric,
                "train_missing_rate": feature.train_missing_rate,
                "current_missing_rate": feature.current_missing_rate,
                "details": feature.details_json,
            }
            for feature in features
        ],
        "alerts": [
            {
                "severity": alert.severity,
                "message": alert.message,
                "recommendation": alert.recommendation,
            }
            for alert in alerts
        ],
        "recommendations": _recommendations(drift_run.decision),
        "technical_notes": [
            "Scores sao heuristicos e servem como apoio operacional.",
            "Drift nao prova queda de performance sem ground truth.",
            "Datasets e relatorios sao versionados para reprodutibilidade.",
        ],
    }


def _recommendations(decision: str | None) -> list[str]:
    if decision == "retrain":
        return ["Validar impacto no modelo.", "Avaliar retreino com aprovacao humana.", "Investigar features severas."]
    if decision == "monitor":
        return ["Aumentar frequencia de monitoramento.", "Comparar proximas janelas de dados."]
    return ["Manter acompanhamento normal.", "Preservar historico das proximas execucoes."]
