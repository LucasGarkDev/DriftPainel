from html import escape

from app.reports.json_report import build_json_report


def build_html_report(project, training_dataset, current_dataset, drift_run, features, alerts) -> str:
    payload = build_json_report(project, training_dataset, current_dataset, drift_run, features, alerts)
    feature_rows = "\n".join(
        """
        <tr>
          <td>{feature_name}</td>
          <td>{feature_type}</td>
          <td>{drift_detected}</td>
          <td>{severity_score:.2f}</td>
          <td>{severity_label}</td>
          <td>{statistical_test}</td>
          <td>{p_value}</td>
          <td>{distance_metric}</td>
        </tr>
        """.format(**{key: escape(str(value)) if isinstance(value, str) else value for key, value in feature.items()})
        for feature in payload["feature_ranking"]
    )
    alert_items = "".join(
        f"<li><strong>{escape(alert['severity'])}</strong>: {escape(alert['message'])} {escape(alert['recommendation'])}</li>"
        for alert in payload["alerts"]
    )
    recommendation_items = "".join(f"<li>{escape(item)}</li>" for item in payload["recommendations"])
    notes = "".join(f"<li>{escape(item)}</li>" for item in payload["technical_notes"])
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8" />
  <title>DriftPainel Drift Report</title>
  <style>
    body {{ font-family: Inter, Arial, sans-serif; color: #17202A; margin: 32px; }}
    table {{ border-collapse: collapse; width: 100%; margin-top: 12px; }}
    th, td {{ border: 1px solid #D8DEE4; padding: 8px; text-align: left; }}
    th {{ background: #F3F6F8; }}
    .score {{ font-size: 32px; font-weight: 700; }}
  </style>
</head>
<body>
  <h1>DriftPainel Drift Report</h1>
  <h2>Project</h2>
  <p><strong>{escape(project.name)}</strong><br />{escape(project.description or "")}</p>
  <h2>Dataset Comparison</h2>
  <ul>
    <li>Dataset de treino: {escape(training_dataset.filename)} ({training_dataset.row_count} linhas, {training_dataset.column_count} colunas)</li>
    <li>Dataset atual: {escape(current_dataset.filename)} ({current_dataset.row_count} linhas, {current_dataset.column_count} colunas)</li>
    <li>Data da analise: {escape(str(drift_run.finished_at or drift_run.created_at))}</li>
  </ul>
  <h2>Overall Drift</h2>
  <p class="score">{drift_run.overall_drift_score}</p>
  <p>Decisao: <strong>{escape(str(drift_run.decision))}</strong></p>
  <p>Features com drift: {payload['overall_drift']['features_with_drift']}</p>
  <h2>Feature Ranking</h2>
  <table>
    <thead>
      <tr><th>feature_name</th><th>feature_type</th><th>drift_detected</th><th>severity_score</th><th>severity_label</th><th>statistical_test</th><th>p_value</th><th>distance_metric</th></tr>
    </thead>
    <tbody>{feature_rows}</tbody>
  </table>
  <h2>Alerts</h2>
  <ul>{alert_items}</ul>
  <h2>Recommendations</h2>
  <ul>{recommendation_items}</ul>
  <h2>Technical Notes</h2>
  <ul>{notes}</ul>
</body>
</html>
"""
