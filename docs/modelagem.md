# Modelagem dos dados

Esta página descreve **o desenho do experimento de modelagem**: qual problema o modelo
resolve, sobre que unidade de análise ele opera, quais variáveis entram, quais técnicas foram
comparadas, qual foi escolhida e como o resultado é avaliado.

O modelo responde à primeira metade da pergunta do projeto — **que tipos de uso existem** —
e é a base dos três objetivos: depois que cada viagem tem um tipo de uso, o *onde* e o
*quando* (saldo por estação, estações-alvo da assinatura, mapa da expansão) são somas por
estação e por hora, feitas na [avaliação](avaliacao.md).

## Problema

**Agrupar as viagens de maio de 2023 em 4 a 8 tipos de uso, pela hora, pelo dia, pela duração
e pela distância, sem usar o tipo de usuário** — objetivo do
[Canvas](pbl/canvas-do-problema.md) e dos [critérios de sucesso](criterios-sucesso.md).

É um problema **não supervisionado** (agrupamento): não há rótulo "tipo de uso" na base. O
`member_casual` existe, mas é justamente o que se quer descobrir de outro jeito — se ele
entrasse, os grupos separariam membros de avulsos por construção, e a pergunta do Marketing
("que avulsos usam como membros?") ficaria sem resposta.

| Notebook | O que faz |
|:---|:---|
| `04-0-modelagem-cluster.ipynb` | compara 40 configurações de 4 algoritmos e escolhe pela regra declarada |
| `04-1-modelagem-cotovelo.ipynb` | confere o número de grupos pelo cotovelo do K-Means |
| `05-avaliacao.ipynb` | mede silhueta, estabilidade, generalização e a separação de membros |

## Unidade de análise

Um registro por **viagem** (`data/processed/viagens_preparadas.parquet`, 3.439.695 viagens).

O uso é uma propriedade da viagem — a mesma estação recebe ida ao trabalho às 8h e passeio no
sábado. Agrupar estações misturaria os usos; agrupar viagens os separa e permite, depois,
**somar cada uso por estação**.

## Variáveis

| Variável | Pergunta | Na distância? |
|:---|:---|:-:|
| `fim_de_semana` (sábado, domingo ou feriado) | quando — dia | sim |
| `hora_sin`, `hora_cos` | quando — hora | sim |
| `log_duracao` | quanto — tempo | sim |
| `log_distancia` | quanto — espaço | sim |
| `member_casual` | quem | **não** — descreve e avalia |
| `rideable_type`, estações, coordenadas | com o quê, onde | **não** — descrevem e somam |

As cinco variáveis são padronizadas **dentro do pipeline** (`StandardScaler` → algoritmo),
gravado em `models/agrupamento.joblib`. A construção está em
[Preparação](preparacao.md#construir-os-atributos-derivados-33).

## Técnicas comparadas

Quatro algoritmos de **três famílias**, cada um com *k* de 4 a 8 e hiperparâmetros próprios —
**40 configurações**:

| Família | Algoritmo | Hiperparâmetros variados | Por que entra |
|:---|:---|:---|:---|
| centroides | **K-Means** | *k*; inicialização `k-means++` ou aleatória | referência; centros interpretáveis; classifica viagem nova pela distância |
| centroides | **Mini Batch K-Means** | *k* | a mesma ideia em lotes, para a base crescer mês a mês |
| hierárquico | **Birch** | *k*; limiar 1,0, 1,5 e 2,0 | resume a base numa árvore e agrupa os resumos: escala para milhões de linhas |
| probabilístico | **Mistura de Gaussianas** | *k*; covariância completa ou diagonal | grupos elípticos e de tamanhos diferentes; atribuição suave |

Ficaram fora, com motivo: **DBSCAN/HDBSCAN** (densidade) — custo quadrático em 3,4 milhões
de viagens e, na EDA, o uso forma um contínuo, sem vales de densidade; **aglomerativo
clássico** — guarda a matriz de distâncias, inviável nesta base.

### Regra de escolha (declarada antes de rodar)

Todas as configurações são ajustadas na **mesma amostra aleatória de 300 mil viagens**
(semente 42) e medidas na mesma subamostra de 10 mil para a silhueta.

1. **Admissão** — de 4 a 8 grupos; o menor com pelo menos 3% das viagens; nenhum com mais de
   60%. Um grupo de 1% não vira ação; um de 70% não é um tipo, é a base.
2. **Escolha** — entre as admitidas, a **maior silhueta**.
3. **Conferência** — o cotovelo do K-Means (04-1) e o Davies-Bouldin.
4. **Implantação** — o vencedor é reajustado na base inteira.

## Resultados

40 configurações, **37 admitidas** (as 3 recusadas têm um grupo com menos de 3%). O melhor de
cada algoritmo:

| Algoritmo | Melhor configuração | Silhueta | Davies-Bouldin | Menor grupo | Maior grupo |
|:---|:---|---:|---:|---:|---:|
| **K-Means** | *k* = 8, `k-means++` | **0,277** | **1,15** | 8,8% | 17,0% |
| Mini Batch K-Means | *k* = 7 | 0,274 | 1,21 | 8,9% | 24,9% |
| Birch | *k* = 5, limiar 2,0 | 0,248 | 1,27 | 17,3% | 23,6% |
| Mistura de Gaussianas | *k* = 5, covariância diagonal | 0,213 | 1,60 | 10,3% | 37,9% |

![Silhueta por k](imagens/modelagem/silhueta-por-k.png)

- O **K-Means vence** nos dois índices e com grupos equilibrados.
- O **Mini Batch** fica a 0,003: é a alternativa se a base crescer a ponto de não caber na
  memória.
- O **Birch** fica abaixo da meta de 0,25 do Canvas.
- A **mistura de Gaussianas** é a pior e a mais desequilibrada: os componentes se
  sobrepõem nas variáveis em log, e a silhueta, que mede distância e não probabilidade, a
  penaliza.

Reajustado na base inteira (11 s), o K-Means concorda com o ajuste na amostra em **ARI
0,935**, e dois ajustes com a mesma semente dão o mesmo resultado (ARI 1,0).

### Conferência pelo cotovelo

![Cotovelo](imagens/modelagem/cotovelo.png)

A curva de inércia **não tem quebra nítida**: o cotovelo formal fica em *k* = 5, mas a
distância à reta é quase igual de 4 a 6 e cai devagar até 8. Silhueta e cotovelo
**divergem**, e a escolha fica com *k* = 8 porque (1) a regra foi declarada antes e o cotovelo
só confere; (2) a silhueta favorece 8 (0,277 contra 0,270); (3) com 5 grupos os trajetos
curtos de manhã, tarde e noite se juntam — e a redistribuição precisa justamente dessa
separação por faixa horária (`reports/tables/modelagem/k5-contra-k8.csv`).

!!! warning "Ressalva"
    A estrutura é **fraca a moderada** (silhueta 0,28): o uso de bicicleta é um contínuo, e os
    tipos são cortes úteis nele, não grupos naturalmente isolados. Por isso a implantação
    marca as viagens de fronteira para revisão.

## Os tipos de uso

As letras seguem a participação de membros, do maior para o menor. Os nomes são gerados a
partir do perfil (dia, hora típica e duração), por `nomear_tipo` em `src/model/uso.py`.

| Tipo | Nome | Viagens | Membros | Hora típica | Duração mediana | Distância mediana |
|:-:|:---|---:|---:|---:|---:|---:|
| A | Trajeto curto de dia útil, manhã | 12,5% | 91% | 8h54 | 5,4 min | 0,9 km |
| B | Trajeto curto de dia útil, tarde | 17,4% | 86% | 15h27 | 6,4 min | 0,9 km |
| C | Trajeto curto de dia útil, noite | 14,9% | 85% | 20h29 | 6,8 min | 1,0 km |
| D | Trajeto longo de dia útil, manhã | 11,7% | 81% | 10h08 | 16,6 min | 2,7 km |
| E | Trajeto curto de fim de semana, meio do dia | 9,1% | 79% | 12h29 | 6,9 min | 0,9 km |
| F | Trajeto longo de dia útil, fim da tarde | 16,5% | 77% | 18h01 | 19,3 min | 2,9 km |
| G | Trajeto médio de fim de semana, noite | 8,7% | 75% | 20h26 | 9,1 min | 1,1 km |
| H | Passeio de fim de semana, tarde | 9,2% | 60% | 14h52 | 24,3 min | 3,2 km |

![Uso por hora](imagens/modelagem/uso-por-hora.png)

![Centros](imagens/modelagem/centros.png)

**Leitura.** O dia útil se divide em seis usos pela **hora** e pela **duração**: trajetos
curtos (≈1 km, ≈6 min) de manhã, à tarde e à noite, e trajetos longos (≈3 km, 17–19 min) na
manhã e no fim da tarde — a ida e a volta do trabalho de quem mora longe. O fim de semana tem
três: trajeto curto no meio do dia, trajeto médio à noite e o **passeio** à tarde, o mais
longo e o de menos membros (60%, contra 81% na base).

## Avaliação do modelo

| Medida | Como | Meta |
|:---|:---|:---|
| Silhueta | numa amostra nova de 10 mil viagens | ≥ 0,25 |
| Estabilidade | ARI entre 5 reajustes em amostras diferentes | ≥ 0,80 |
| Generalização | ajuste em 80% da base; classificação dos 20% restantes | ≥ 85% de acerto |
| Separação de membros | qui-quadrado e V de Cramér; razão entre o maior e o menor % de membros | p < 0,05; razão ≥ 1,3 |

Os resultados e a decisão estão em [Avaliação dos resultados](avaliacao.md).
