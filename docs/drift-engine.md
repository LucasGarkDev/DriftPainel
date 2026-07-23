# Drift Engine

O DriftPainel possui dois engines:

- `CustomDriftEngine`: engine funcional padrao.
- `EvidentlyDriftEngine`: adapter com fallback para o engine custom quando Evidently estiver ausente ou incompatível.

Pipeline:

1. Validar datasets.
2. Detectar colunas novas, ausentes e type mismatch.
3. Inferir tipo logico por coluna comum.
4. Selecionar detector via `DetectorFactory`.
5. Calcular metricas estatisticas.
6. Gerar score e label de severidade.
7. Calcular score geral ponderado.
8. Emitir decisao operacional.

Detectores: numerico, categorico, booleano e datetime.
