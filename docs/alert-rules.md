# Regras de Alertas

Decisoes:

- 0-39: `no_action`
- 40-69: `monitor`
- 70-100: `retrain`

Regras adicionais:

- Mais de 30% das features em `high` ou `severe` forca `retrain`.
- Feature critica com score >= 90 forca `retrain`.
- Feature critica e inferida por nome contendo `target`, `label`, `score`, `prediction`, `income`, `revenue`, `churn`, `default`, `risco` ou `risk`.

Alertas:

- `no_action`: severity `info`.
- `monitor`: severity `warning`.
- `retrain`: severity `critical`.
