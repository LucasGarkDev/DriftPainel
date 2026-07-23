# Testes Estatisticos

Numerico:

- Kolmogorov-Smirnov para comparar distribuicoes.
- Wasserstein distance para distancia entre valores.
- Diferenca relativa de media e desvio padrao.
- PSI aproximado por bins.

Categorico:

- Chi-square quando ha categorias suficientes.
- Jensen-Shannon distance para mudanca de distribuicao.
- PSI por contagem de categorias.
- Novas categorias e categorias desaparecidas.

Booleano:

- Diferenca de proporcao.
- Chi-square simples.

Datetime:

- KS sobre timestamps.
- Diferenca de media temporal.
- Mudanca de intervalo.
- Distribuicao mensal via Jensen-Shannon.

Limitacao: drift estatistico nao prova degradacao de performance sem ground truth.
