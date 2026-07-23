# Regras de Scoring

Cada feature recebe score de 0 a 100:

```text
score = statistical_distance_score * 0.45
      + p_value_score * 0.25
      + missingness_drift_score * 0.15
      + cardinality_or_category_shift_score * 0.15
```

Labels:

- 0-24: `none`
- 25-49: `low`
- 50-74: `moderate`
- 75-89: `high`
- 90-100: `severe`

O score geral e uma media ponderada, dando mais peso as features no topo do ranking. A heuristica e documentada como apoio operacional, nao como verdade estatistica absoluta.
