# Entendimento dos dados

Esta página responde a três perguntas sobre o conjunto de dados: **o que existe**, **em que
qualidade** e **o que isso impede ou permite** dentro dos objetivos do projeto.

## Dados iniciais

As quatro partes de maio de 2023 do Citi Bike System Data (ver [Fonte dos dados](fonte-dados.md)),
conferidas por SHA-256 em `data/raw/manifesto_carga.json`. A apuração desta página está em
`notebooks/00-dicionario-dados.ipynb` (dicionário) e `notebooks/01-analise-exploratoria.ipynb`
(descrição, exploração e qualidade). O dicionário completo está em
`references/dicionario-de-dados.md` e `data/processed/dicionario.csv`.

## Descrição dos dados

### Grão

Cada linha é uma **viagem** (`ride_id`), e o `ride_id` é único nas quatro partes juntas
(3.453.144 viagens, nenhuma repetida).

A tabela é **achatada**: embute duas vezes a dimensão estação (origem e destino, cada uma com
nome, código, latitude e longitude), a dimensão tempo (início e fim), o tipo de bicicleta e o
tipo de usuário. Não existe tabela de estações: quando a pergunta é sobre a estação (saldo,
estações-alvo, mapa de uso), as viagens de cada tipo de uso são somadas por estação
(notebook 05).

### Grupos de colunas

| Dimensão | Exemplos de colunas |
|:---|:---|
| Estação de origem | `start_station_name`, `start_station_id`, `start_lat`, `start_lng` |
| Estação de destino | `end_station_name`, `end_station_id`, `end_lat`, `end_lng` |
| Tempo | `started_at`, `ended_at` |
| Perfil da viagem | `rideable_type`, `member_casual` |
| Métricas | contagem de viagens; `duracao_min` e `distancia_km` (derivadas) |

### Cobertura frente aos critérios de sucesso

| Requisito | Situação |
|:---|:---|
| Quando a viagem acontece: hora e dia (objetivo 1) | **atendida** — `started_at` em todas as viagens; o Memorial Day vem do calendário de feriados |
| Quanto: duração e distância (objetivo 1) | **atendida** — derivadas de início, fim e coordenadas |
| Saldo por estação e faixa horária (objetivo 1) | **atendida** — com as 4 partes juntas; com uma parte só seria **enviesada** |
| Tipo de usuário para achar casuais com perfil de membro (objetivo 2) | **atendida** — `member_casual` em todas as viagens |
| Posição das estações para o mapa de uso (objetivo 3) | **atendida** — mediana das coordenadas das viagens |
| Ocupação das docas (meta de negócio do objetivo 1) | **inviável com esta base** — vem do feed GBFS |
| Pessoas, e não viagens (objetivo 2) | **inviável** — a base não identifica o usuário; a conversão é estimada por premissa |
| Estações de Jersey City e Hoboken | **parcial** — só aparecem como destino |

## Qualidade dos dados

### Valores sentinela

A base não usa códigos de sentinela: a ausência é gravada como célula vazia. Os casos que
funcionam como sentinela são:

| Sentinela | Significado |
|:---|:---|
| estação vazia com coordenada preenchida | elétrica retirada ou largada fora de uma doca (25 viagens) |
| coordenada `(0, 0)` | erro de registro: o ponto fica no Golfo da Guiné (1 viagem, no destino) |
| estações "Morgan Loading Docks", "Shop Morgan" etc. | não são estações do público, e sim oficina e depósito da operação |

As regras que tratam esses casos estão no notebook 02 (regras 3, 4 e 6). Exceção deliberada:
"Morgan Ave & …" são estações **públicas** do Brooklyn e **não** são removidas — por isso a
lista de estações operacionais é explícita (`src/config.py`), e não um padrão de texto.

### Achados que mudam a análise

1. **As quatro partes do mês são cortadas pela estação de destino, não pelo tempo.** Na parte
   1, 24 estações têm zero destinos e centenas de origens; as partes 1 e 2 se sobrepõem no
   tempo. → A base passou a ser as quatro partes integradas (notebook 02); com elas, origens
   e destinos de cada estação ficam quase iguais no mês (Spearman 0,999).
2. **A ausência de estação é estrutural, não aleatória** (0,24% das viagens): as viagens sem
   destino duram ~110 minutos (contra 10) e dois terços são elétricas — bicicletas não
   devolvidas numa doca. → Removidas, porque sem as duas pontas não há distância confiável
   nem estação onde somá-las no saldo; a perda é registrada.
3. **41 estações só aparecem como destino** — quase todas de Jersey City e Hoboken, cujas
   origens estão num arquivo separado. → As viagens que chegam a elas ficam; no saldo por
   estação essas 41 aparecem sem saídas, e a limitação é declarada.
4. **Durações de cauda longa**: a viagem típica dura 10 minutos, mas há viagens de segundos e
   de 50 dias. O IQR marcaria ~6% das viagens, quase todas passeios legítimos — um dos usos
   que o projeto quer achar. → A limpeza usa limites de domínio (1 min, 3 h e 40 km/h), e o
   modelo usa o log da duração e da distância.
5. **Ida e volta à mesma estação** (distância zero) é comportamento real de passeio: mais
   longa, de avulso e de fim de semana. → Mantida; o log(1 + km) a preserva.
7. **O saldo do mês some, o do pico não.** No mês, origens e destinos de cada estação são
   quase iguais (Spearman 0,999); na manhã de dia útil, estações residenciais esvaziam e as
   de escritório acumulam. → A redistribuição usa o saldo por faixa horária.
8. **Dia útil e fim de semana têm formas de uso diferentes** (picos curtos às 8h e 17h ×
   mancha larga de viagens longas à tarde). → Hora, dia e duração entram juntos num
   agrupamento.
6. **O código da estação perde o zero final** se lido como número (`6364.10` vira `6364.1`)
   e passa a não casar com a mesma estação lida como texto. → Lido como texto; e, como é 1:1
   com o nome, o nome é a chave.

## Dimensões-chave

A **viagem** é a unidade de análise; as dimensões abaixo são derivadas dela.

| Valor | Descrição | Regra de derivação |
|:---|:---|:---|
| `duracao_min` | quanto tempo | `ended_at − started_at`, em minutos |
| `distancia_km` | quanto espaço | haversine entre as coordenadas de origem e destino (linha reta) |
| `fim_de_semana` | dia não útil | sábado, domingo ou feriado federal dos EUA |
| `hora_sin`, `hora_cos` | hora do dia | hora com minutos num círculo de 24 h |
| `tipo_de_uso` | resultado do modelo | grupo do k-means, com letra e nome de negócio |
| `saldo_por_dia` (estação × faixa) | desequilíbrio no pico | (chegadas − saídas) por dia útil na faixa horária |
| `lat`, `lng` (estação) | posição no mapa | mediana das coordenadas das viagens que saem da estação |

## Limitações

- **Saldo de viagens, não ocupação** (objetivo 1): sem o feed GBFS não dá para saber quando a
  estação de fato fica vazia; o saldo mostra a pressão, não o estoque.
- **Viagens, não pessoas** (objetivo 2): a conversão de casuais é estimada por premissa.
- **Um só mês** (todos): maio é primavera; inverno e férias podem ter outros usos. O
  monitoramento mensal (notebook 06) existe para detectar isso.
- **Jersey City e Hoboken**: as origens estão no arquivo `JC-…`, não incluído.
