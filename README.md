# Análise de nascimentos prematuros e a termo — SINASC 2025

## Sobre o projeto

Este projeto consiste em uma análise estatística dos nascimentos de mães residentes no município de São Paulo durante o ano de 2025, utilizando dados do Sistema de Informações sobre Nascidos Vivos (SINASC).

O objetivo foi investigar a associação entre o número de consultas de pré-natal e a idade gestacional ao nascimento, avaliando se essa associação permanece entre os nascimentos a termo.

## Tecnologias utilizadas

- Python 3.13
- Pandas
- NumPy
- SciPy
- Matplotlib

## Metodologia

Foram realizadas as seguintes etapas:

1. Leitura e seleção das variáveis da base de dados.
2. Limpeza e tratamento dos dados.
3. Separação dos nascimentos em dois grupos: a termo e prematuros.
4. Análise estatística descritiva.
5. Cálculo das correlações de Pearson e Spearman.
6. Construção de gráficos e visualizações.

## Principais resultados

- Base final de 122.617 nascimentos.
- 89,0% dos nascimentos foram classificados como a termo.
- 11,0% dos nascimentos foram classificados como prematuros.
- Foram observadas correlações positivas fracas entre consultas de pré-natal e semanas de gestação.

## Visualizações

### Distribuição das semanas de gestação

![Histograma de semanas de gestação](resultados/hist_semanas.png)

### Distribuição das consultas de pré-natal

![Histograma de consultas de pré-natal](resultados/hist_prenatal.png)

### Distribuição do peso ao nascer

![Histograma de peso](resultados/hist_peso.png)

### Associação entre consultas de pré-natal e semanas de gestação — base completa

![Dispersão da base completa](resultados/dispersao_todo.png)

### Associação entre consultas de pré-natal e semanas de gestação — nascimentos a termo

![Dispersão dos nascimentos a termo](resultados/dispersao_termo.png)

## Limitações

A análise identifica associações entre variáveis, mas não permite estabelecer relações de causalidade. Os resultados se restringem à população analisada.

## Fonte dos dados

Sistema de Informações sobre Nascidos Vivos (SINASC) — Secretaria Municipal da Saúde de São Paulo.

## Autoria

Projeto acadêmico desenvolvido individualmente como exercício de análise estatística e programação em Python.
Artigo completo

O artigo apresenta a metodologia, as análises estatísticas, os resultados e as conclusões do projeto.

[Visualizar artigo completo (PDF)](./Artigo.pdf)
