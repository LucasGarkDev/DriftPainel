from app.reports.json_report import build_json_report


def build_markdown_report(project, training_dataset, current_dataset, drift_run, features, alerts) -> str:
    payload = build_json_report(project, training_dataset, current_dataset, drift_run, features, alerts)
    lines = [
        "# DriftPainel Drift Report",
        "",
        "## Project",
        "",
        f"- Nome: {payload['project']['name']}",
        f"- ID: {payload['project']['id']}",
        "",
        "## Dataset Comparison",
        "",
        f"- Dataset de treino: {training_dataset.filename} ({training_dataset.row_count} linhas, {training_dataset.column_count} colunas)",
        f"- Dataset atual: {current_dataset.filename} ({current_dataset.row_count} linhas, {current_dataset.column_count} colunas)",
        f"- Data da analise: {drift_run.finished_at or drift_run.created_at}",
        "",
        "## Overall Drift",
        "",
        f"- Score geral: {drift_run.overall_drift_score}",
        f"- Decisao: {drift_run.decision}",
        f"- Features com drift: {payload['overall_drift']['features_with_drift']}",
        "",
        "## Feature Ranking",
        "",
        "| feature_name | feature_type | drift_detected | severity_score | severity_label | statistical_test | p_value | distance_metric |",
        "| --- | --- | --- | ---: | --- | --- | ---: | ---: |",
    ]
    for feature in payload["feature_ranking"]:
        lines.append(
            "| {feature_name} | {feature_type} | {drift_detected} | {severity_score:.2f} | {severity_label} | {statistical_test} | {p_value} | {distance_metric} |".format(
                **feature
            )
        )
    lines.extend(["", "## Alerts", ""])
    for alert in payload["alerts"]:
        lines.append(f"- **{alert['severity']}**: {alert['message']} {alert['recommendation']}")
    lines.extend(["", "## Recommendations", ""])
    lines.extend(f"- {item}" for item in payload["recommendations"])
    lines.extend(["", "## Technical Notes", ""])
    lines.extend(f"- {item}" for item in payload["technical_notes"])
    return "\n".join(lines) + "\n"
