# Análise exploratória

Esta página resume **o desenho** da análise exploratória: quais notebooks existem, o que cada
um responde e as decisões metodológicas que valem para todos. Os resultados ficam nas figuras
de `docs/imagens/eda/` e nas tabelas de `reports/tables/eda/`.

## Mapa dos notebooks

| Notebook | Objetivo | Recorte | Saída principal |
|:---|:-:|:---|:---|
| `00-dicionario-dados.ipynb` | todos | as 4 partes de maio, 17 colunas (13 + 4 derivadas) | `data/processed/dicionario.csv`, `references/dicionario-de-dados.md` |
| `01-analise-exploratoria.ipynb` | 1, 2, 3 | as 4 partes de maio, base bruta | 15 figuras e 23 tabelas em `docs/imagens/eda/` e `reports/tables/eda/` |

A coluna **Objetivo** referencia a numeração dos [critérios de sucesso](criterios-sucesso.md).
A EDA alimenta os três objetivos ao mesmo tempo (é uma base só, com um grão só); por isso um
único notebook, organizado pelas etapas do roteiro da disciplina.

## Desenho da EDA

O notebook 01 lê o dicionário e percorre as colunas **pelo tipo** (nominal, contínua,
discreta, temporal), na ordem do roteiro:

| Seção | Técnica | O que responde |
|:---|:---|:---|
| Análises iniciais | volume, tipos, unicidade do `ride_id`, período; **partição dos arquivos** | os dados representam o mês? |
| Univariada | frequências (nominais), histograma + boxplot em log + assimetria e curtose (contínuas), barras (discretas), série diária (temporal), curva de concentração por estação | como cada variável se distribui? |
| Bivariada | boxplot e mediana por grupo + Mann-Whitney (nominal × contínua), V de Cramér (nominal × nominal), % de cada grupo por hora e dia (nominal × tempo) | quais variáveis andam juntas? |
| Multivariada | mapa de calor hora × duração × dia útil/fim de semana; perfil da ida e volta; mapa das estações com o saldo do pico da manhã | existem usos distintos? onde e quando? |
| Valores ausentes | contagem por coluna e perfil das viagens sem estação | a ausência é aleatória ou estrutural? |
| Outliers | regra do IQR comparada com regras de domínio (1 min, 3 h, 40 km/h, área de operação, oficina) | há valor implausível? |
| Correlação | Spearman (amostra de 300 mil viagens) e pares com \|ρ\| ≥ 0,6 | há redundância? |
| Seleção | tabela de decisão por coluna: modelo, reservada, limpeza ou descarte | o que segue para a preparação? |

![](imagens/eda-steps.png)

Principais figuras:

![Partição dos arquivos](imagens/eda/particao-origens-destinos.png)

![Hora × duração × dia](imagens/eda/multivariada-hora-duracao-dia.png)

![Mapa das estações e saldo do pico](imagens/eda/multivariada-mapa-estacoes.png)

### Achados principais

| Achado | Consequência |
|:---|:---|
| As 4 partes do mês são cortadas pela estação de destino, não pelo tempo | integrar as 4 partes; uma parte sozinha dá saldo por estação errado |
| Dia útil tem dois picos de viagens curtas (8h e 17–18h); fim de semana, uma mancha larga de viagens longas à tarde | existem usos distintos; hora, dia e duração juntos os separam |
| Membro tem padrão casa–trabalho (8,5 min na clássica); avulso, de lazer (16,6 min) | `member_casual` descreve os usos, mas fica fora do modelo |
| Ida e volta (3,3% das viagens) é mais longa, 34% de avulso (contra 19%) e mais de fim de semana | a combinação duração alta + distância zero já a distingue |
| No mês, o saldo por estação é 0,5% do movimento; na manhã de dia útil, 104 estações esvaziam e 125 acumulam mais de 10 bicicletas por dia | a redistribuição usa o saldo por faixa horária |
| 10% das estações respondem por 36% das origens e destinos | poucas estações por turno cobrem boa parte do desequilíbrio |
| Durações de semanas e velocidades impossíveis não são deslocamento | cortar em 1 min, 3 h e 40 km/h, e não pelo IQR |

### Escolhas metodológicas

- **Ler as quatro partes juntas** — cada parte é cortada pela estação de destino; uma parte
  sozinha mostra estações sem nenhuma chegada e um saldo falso.
- **Mediana, e não média** — duração e distância têm cauda longa; a média de duração é quase
  o dobro da mediana.
- **Limites de domínio, e não o IQR, para outliers** — o IQR cortaria ~6% das viagens, quase
  todas passeios reais de 40 a 80 minutos: justamente um dos usos procurados.
- **Percentual de cada grupo, e não volume, ao comparar membros e avulsos** — os membros são
  4 vezes mais numerosos e dominariam qualquer contagem absoluta.
- **Média por dia, e não contagem, por dia da semana** — maio de 2023 tem cinco segundas,
  terças e quartas e só quatro dos outros dias.
- **Saldo por dia útil na faixa horária, e não no mês** — no mês, o que sai de uma estação
  volta a ela; o desequilíbrio que o caminhão corrige é o do pico.
- **Amostragem só no que tem custo quadrático ou é visual** — correlação e boxplots usam uma
  amostra aleatória (semente 42); contagens, medianas e testes usam a base inteira.
- **`member_casual` não entra no modelo** — senão os grupos separariam membros de avulsos por
  construção, e a pergunta do Marketing ficaria sem resposta.

## Reprodução

```bash
uv run invoke notebooks                          # executa 00 a 06 em ordem
uv run invoke notebooks --de 01-analise-exploratoria
```

Toda figura é gravada em `docs/imagens/<fase>/` e toda tabela em `reports/tables/<fase>/` no
momento em que é produzida, para que nada exista só na tela do notebook.

## Dados por trás de cada gráfico

A função `salvar_figura` (`src/utils/io.py`) grava a figura em PNG e, na mesma chamada, a
tabela que a originou em `reports/tables/<fase>/<mesmo nome>.csv`, com **separador `;` e
vírgula decimal** (abre direto no Excel em português). Assim o dado não tem como divergir do
gráfico.
