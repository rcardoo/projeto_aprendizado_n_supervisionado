# Avaliação dos resultados

Enquanto a avaliação feita em [Modelagem dos dados](modelagem.md) é **técnica**, esta página
olha para o **projeto como um todo**: os resultados respondem à pergunta de negócio, quanto
eles valem, o processo foi conduzido corretamente, e o que fazer em seguida. A apuração está
em `notebooks/05-avaliacao.ipynb`, e o resumo em `reports/05-avaliacao.json`.

## Confronto com os critérios de aceite

| Objetivo | Critério | Meta | Obtido | Crítico |
|:-:|:---|:---|:---|:-:|
| 1 | Número de tipos de uso | 3 a 8 | **8** | sim |
| 1 | Menor tipo de uso | ≥ 3% das viagens | **8,7%** | sim |
| 1 | Separação (silhueta, amostra nova) | ≥ 0,25 | **0,277** | sim |
| 1 | Estabilidade (ARI em 5 reajustes) | ≥ 0,80 | **0,965** (mín. 0,955) | sim |
| 1 | Viagem nova classificada igual (20% deixados de fora) | ≥ 85% | **98,3%** | sim |
| 1 | Cada tipo descrito por hora, dia, duração e distância | todos | **8 de 8** | sim |
| 1 | Saldo por estação no pico, com o uso predominante | manhã e tarde | **1.831 e 1.848 estações** | sim |
| 2 | `member_casual`, fora do modelo, distingue os tipos | razão ≥ 1,3; p < 0,05 | **razão 1,51; p < 0,001** | sim |
| 2 | % de viagens de casuais em usos de membro | medido | **41,1%** | sim |
| 2 | Estações-alvo da assinatura | lista | **1.823 estações** | não |
| 3 | Mapa do uso predominante | mapa | **1.820 estações** | não |
| 3 | Perfil de uso por estação | tabela | **1.820 estações** | não |

**12 de 12 critérios atendidos, os 9 críticos entre eles.** Os números estão em
`reports/tables/avaliacao/criterios.csv`.

## Respostas à pergunta de negócio

### Que tipos de uso existem?

Oito, todos com pelo menos 8,7% das viagens:

![Participação dos tipos de uso](imagens/avaliacao/p1-participacao.png)

| Tipo | Nome | Viagens | Membros |
|:-:|:---|---:|---:|
| A | Trajeto curto de dia útil, manhã | 12,5% | 91% |
| B | Trajeto curto de dia útil, tarde | 17,4% | 86% |
| C | Trajeto curto de dia útil, noite | 14,9% | 85% |
| D | Trajeto longo de dia útil, manhã | 11,7% | 81% |
| E | Trajeto curto de fim de semana, meio do dia | 9,1% | 79% |
| F | Trajeto longo de dia útil, fim da tarde | 16,5% | 77% |
| G | Trajeto médio de fim de semana, noite | 8,7% | 75% |
| H | Passeio de fim de semana, tarde | 9,2% | 60% |

O tipo de usuário, que **não** entrou no modelo, muda de um tipo para outro (de 91% de membros
no trajeto curto da manhã a 60% no passeio de fim de semana; qui-quadrado p < 0,001, V de
Cramér 0,20): os grupos capturam um comportamento real, e não só uma divisão matemática.

### Onde e quando? — Operações (redistribuição)

O saldo é **chegadas − saídas por dia útil** em cada estação, na faixa de pico (manhã 7–10h,
tarde 16–19h), com o uso que mais passa por ela:

| Pico | Estação | Saldo por dia útil | Uso predominante | Ação |
|:---|:---|---:|:---|:---|
| manhã | Greenwich St & Hubert St | +68,7 | A · trajeto curto, manhã | recolher |
| manhã | North Moore St & Greenwich St | +68,5 | A · trajeto curto, manhã | recolher |
| manhã | E 47 St & Park Ave | +66,4 | A · trajeto curto, manhã | recolher |
| tarde | North Moore St & Greenwich St | −117,6 | B · trajeto curto, tarde | reabastecer |
| tarde | E 47 St & Park Ave | −63,5 | F · trajeto longo, fim da tarde | reabastecer |
| tarde | Greenwich St & Hubert St | −60,5 | B · trajeto curto, tarde | reabastecer |

![Mapa da redistribuição](imagens/avaliacao/redistribuicao-mapa.png)

As mesmas estações de escritório (Tribeca, Midtown East) **enchem de manhã e esvaziam à
tarde**: o caminhão que recolhe às 10h precisa repor às 16h. No mês, esse saldo some (o que
chega de manhã sai à tarde) — por isso a redistribuição usa a faixa horária. De manhã, 80%
das 20 estações mais desequilibradas têm o trajeto curto (A) como uso predominante; à tarde,
85% têm o trajeto longo do fim da tarde (F): a volta para casa é mais longa que a ida.

### Onde e quando? — Marketing (assinatura)

Os **usos de membro** são os tipos com fatia de membros acima da média da base (80,5%): A, B,
C e D — os trajetos de dia útil. **41,1% das viagens de casuais** (274.871 de 669.319) caem
neles: são casuais que já se deslocam como membros e pagam mais por isso.

| Estação (fora do entorno do Central Park) | Viagens de casuais em usos de membro | Fatia dos casuais da estação |
|:---|---:|---:|
| 10 Ave & W 14 St | 1.250 | 26% |
| West St & Chambers St | 1.218 | 33% |
| 12 Ave & W 40 St | 1.127 | 26% |
| West St & Liberty St | 978 | 32% |
| Broadway & W 25 St | 975 | 46% |

As 4 primeiras da lista completa ficam no entorno do Central Park, onde boa parte dos
casuais é turista e não vira assinante: a lista as **marca**, e a aplicação permite tirá-las.

### Onde e quando? — Expansão (uso por estação)

![Mapa do uso predominante](imagens/avaliacao/mapa-uso-por-estacao.png)

O uso predominante da maioria das estações é de dia útil (B, F e C). As estações com mais
fim de semana são **menos movimentadas e mais ao sul** (latitude mediana 40,714 contra 40,754): o quartil com mais lazer
tem mediana de 796 viagens no mês, contra 1.575 no de menos lazer. Para a Expansão: doca
nova em área de lazer rende menos viagens, mas atrai o público que ainda não é membro.

## Impacto operacional e financeiro

As premissas estão declaradas no notebook (`reports/tables/avaliacao/impacto-premissas.csv`)
e são **estimativas**, a confirmar no piloto:

| Premissa | Valor | Fonte |
|:---|---:|:---|
| Preço da anuidade | US$ 205 | tabela de preços do Citi Bike, 2023 |
| Preço da viagem avulsa | US$ 4,49 | tabela de preços do Citi Bike, 2023 |
| Viagens de um casual no mês | 3 | premissa: a base não identifica pessoas |
| Conversão da campanha dirigida | 5% | meta do Canvas |
| Bicicletas por caminhão · paradas por hora | 30 · 3 | premissa operacional |
| Custo da hora de caminhão | US$ 60 | premissa: motorista + veículo |

**Operacional.** Repor as 20 estações que mais esvaziam em cada pico exige mover
**1.842 bicicletas por dia útil**, ou **13,4 horas de caminhão** — cerca de
**US$ 200 mil por ano**. Em troca, as retiradas que deixariam de ser perdidas por estação
vazia valem, ao preço da viagem avulsa, **US$ 1,02 milhão por ano**: cada dólar de rota
dirigida preserva cerca de cinco em viagens. É o teto do ganho (supõe que toda bicicleta
reposta é retirada), e o piloto mede o valor real.

**Financeiro (Marketing).** Com 3 viagens por casual no mês, os 274.871 trajetos viram
91.624 pessoas; 5% de conversão dá **4.581 novos membros e US$ 939 mil por ano em
anuidades**. A sensibilidade (`impacto-financeiro-sensibilidade.csv`) vai de US$ 225 mil
(5 viagens por pessoa, 2% de conversão) a US$ 2,8 milhões (2 viagens, 10%).

| Indicador | Valor |
|:---|---:|
| Bicicletas a mover por dia útil (top 20 estações, 2 picos) | 1.842 |
| Horas de caminhão por dia útil | 13,4 |
| Custo anual das rotas de pico dirigidas | US$ 200.000 |
| Valor anual das retiradas preservadas no pico | US$ 1.017.546 |
| Viagens de casuais em usos de membro (mês) | 274.871 |
| Convertidos no cenário base | 4.581 |
| Receita de anuidades no cenário base | US$ 939.143 por ano |

## Revisão do processo

| Item | Situação | Evidência ou consequência |
|:---|:---|:---|
| Integração das 4 partes | conferida | total do manifesto e `ride_id` sem repetição |
| Variáveis de uso | conferidas | hora no círculo e Memorial Day como dia não útil (`assert`) |
| Vazamento de rótulo | evitado | `member_casual` fora do modelo; usado só para descrever e avaliar |
| Escolha do algoritmo | regra declarada antes | admissão + maior silhueta; 4 algoritmos de 3 famílias |
| Escolha de *k* | dois critérios | silhueta (8) e cotovelo (5) divergem; ver [Modelagem](modelagem.md#conferencia-pelo-cotovelo) |
| Generalização | medida | 5 reajustes (ARI 0,965) e 20% deixados de fora (98,3%) |
| Saldo de redistribuição | limitado | é saldo de viagens, não ocupação das docas |
| Pessoas × viagens | limitado | a conversão é estimada por premissa |
| Período | limitado | só maio de 2023 |
| Jersey City e Hoboken | limitado | origens em outro arquivo |

## Próximos passos

| Ação | Responsável | Prazo |
|:---|:---|:---|
| Publicar a aplicação e as listas para Operações e Marketing | Pablo Magalhães Holanda | 14/12/2026 |
| Janela sombra: comparar as listas com as rotas atuais | Pablo Magalhães Holanda | 14/12/2026 a 12/01/2027 |
| Pedir o feed GBFS de ocupação e incluir no pipeline | Pablo Magalhães Holanda | 12/01/2027 |
| Incluir as viagens de Jersey City (arquivo `JC-…`) | José Ricardo Teixera Lages Sampaio · Gustavo de Oliveira Rocha | 31/01/2027 |
| Rodar os tipos de uso em um mês de inverno e comparar (PSI) | Dalton Linconl Saraiva Damasceno Lima | 28/02/2027 |
| Piloto dirigido: rotas de pico e campanha nas estações-alvo | Pablo Magalhães Holanda, com Operações e Marketing | 13/01/2027 a 13/03/2027 |
| Retreinar o modelo (semestral) | Dalton Linconl Saraiva Damasceno Lima | 06/2027 |

## Decisão

**Implantar**, como apoio ao planejamento (e não como regra automática): todos os critérios
críticos foram atendidos, e o retorno estimado (US$ 1,0 milhão em viagens e US$ 0,9 milhão em
anuidades por ano, contra US$ 200 mil em rotas) justifica o piloto. A implantação segue em
janelas — sombra, piloto e escala — descritas em [Implementação](implementacao.md).
