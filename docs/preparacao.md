# Preparação dos dados

Esta página descreve **o que foi feito com os dados** entre a origem e a modelagem: como eles
são materializados, que regras de limpeza foram aplicadas, que variáveis foram construídas e
como a transformação é conferida.

## Arquitetura em camadas

```mermaid
flowchart TD
    A["Origem S3<br/>zip anual de 2023, 4 CSV de maio"] -->|"src/data/ingestao.py"| B
    B["data/raw<br/>4 CSV imutáveis + manifesto"] -->|"notebook 02"| C
    C["data/processed/viagens_tratadas.parquet<br/>3.439.695 viagens, 12 colunas"] -->|"notebook 03"| D
    D["data/processed/viagens_preparadas.parquet<br/>5 variáveis de uso + colunas reservadas"]
```

| Camada | Diretório | Papel |
|:---|:---|:---|
| Bruta | `data/raw/202305-citibike-tripdata_{1..4}.csv` | cópia imutável da origem |
| Curada | `data/processed/viagens_tratadas.parquet` | viagens integradas, limpas e tipadas |
| Preparada | `data/processed/viagens_preparadas.parquet` | variáveis de uso (entrada do modelo) e colunas reservadas (descrição) |

## Materialização da camada bruta

As quatro partes de maio são gravadas em `data/raw` exatamente como o Citi Bike as publica
(CSV, uma por arquivo), sem renomear nem converter: o CSV original é a prova do que foi
analisado.

```
data/raw/202305-citibike-tripdata_1.csv   1.000.000 viagens
data/raw/202305-citibike-tripdata_2.csv   1.000.000 viagens
data/raw/202305-citibike-tripdata_3.csv   1.000.000 viagens
data/raw/202305-citibike-tripdata_4.csv     453.144 viagens
data/raw/manifesto_carga.json             SHA-256, linhas e bytes de cada parte
```

A operação é **idempotente**: `src/data/ingestao.py` confere o SHA-256 e o número de linhas
de cada parte contra os valores fixados em `src/config.py`; uma parte que falta é baixada para
um arquivo temporário e só substitui o destino depois de conferida.

!!! note "Decisão técnica"
    As camadas curada e preparada são gravadas em **Parquet** e não em CSV: preservam os tipos
    (data, categoria) e são lidas em segundos. As tabelas de resultado voltam a ser CSV com
    `;` e vírgula decimal, porque são lidas também por gente de negócio.

## Regras de limpeza

As regras estão em `notebooks/02-ajustes-dados.ipynb` e são aplicadas numa única passada
sobre as quatro partes, sem alterá-las. O efeito de cada uma fica em
`reports/tables/preparacao/02-ajustes.csv`.

| # | Regra | Motivo | Efeito |
|:-:|:---|:---|---:|
| 1 | Integrar as 4 partes do mês, conferindo o total contra o manifesto e a unicidade do `ride_id` | cada parte é cortada pela estação de destino; uma parte sozinha dá saldo por estação falso | 3.453.144 viagens |
| 2 | Manter só viagens iniciadas em maio | viagens de março e abril que só terminaram em maio não são o uso do mês | −163 |
| 3 | Remover viagens sem estação de origem ou de destino | sem as duas pontas não há distância confiável nem estação onde somar no saldo | −7.758 |
| 4 | Remover coordenadas fora da área de operação (lat 40,4–41,0; lng −74,3 a −73,6) | a coordenada (0, 0) é erro de registro; a única ocorrência já saiu na regra 3, a regra fica como guarda | −0 |
| 5 | Manter durações de 1 minuto a 3 horas | menos de 1 min é desistência; acima de 3 h é falha de devolução, não um tipo de uso | −5.377 |
| 5b | Remover velocidades acima de 40 km/h em linha reta | coordenada errada: bicicleta não anda tão rápido | −26 |
| 6 | Remover viagens de e para as 5 estações de oficina e depósito (lista explícita) | movimento interno da operação, não do público; "Morgan Ave" tem estações públicas, por isso não se usa padrão de texto | −125 |
| 7 | Selecionar 12 colunas e tipar texto como categoria | colunas do modelo e do perfil; os códigos de estação são 1:1 com o nome | — |

Resultado: **3.439.695 viagens (99,61%)**.

## Construir os atributos derivados (3.3)

Em `notebooks/03-preparacao.ipynb`, pela função `construir_variaveis` de `src/model/uso.py` —
a mesma que a aplicação usa para uma viagem nova, para que a fórmula não exista duas vezes.

| Variável | Pergunta | Construção | Por quê |
|:---|:---|:---|:---|
| `fim_de_semana` | quando (dia) | 1 = sábado, domingo ou feriado federal (Memorial Day, 29/05) | a forma do uso muda no dia não útil, não de segunda para terça |
| `hora_sin`, `hora_cos` | quando (hora) | hora com minutos num círculo de 24 h | 23h50 e 0h10 ficam vizinhas |
| `log_duracao` | quanto (tempo) | log dos minutos | a cauda longa deixaria os passeios mais longos mandarem na distância |
| `log_distancia` | quanto (espaço) | log(1 + km em linha reta) | idem; o "1 +" preserva a ida e volta (distância 0) |

Ficam **reservadas** — fora do modelo, para descrever os tipos de uso depois — `member_casual`
(seria vazamento de rótulo), `rideable_type`, as estações e as coordenadas.

![Antes e depois do log](imagens/preparacao/log-duracao-distancia.png)

## Formatar: escala comum (3.5)

As cinco variáveis estão em réguas diferentes (0/1, −1 a 1, log de minutos, log de km). Os
algoritmos medem distância euclidiana, então a de maior variância mandaria: todas são
**padronizadas** (média 0, desvio 1). A padronização é ajustada **dentro do pipeline do
modelo** (`models/agrupamento.joblib`), para que a viagem nova passe exatamente pela mesma
transformação. A tabela da escala está em `reports/tables/preparacao/03-escala.csv`.

- **Codificação de categóricas:** não se aplica — nenhuma categórica entra no modelo.
- **Treino e teste:** o agrupamento não tem rótulo a acertar, então não há divisão
  treino/teste para escolher o modelo. A generalização é medida na avaliação: estabilidade
  entre reajustes e classificação de 20% da base deixada de fora.

## Conferências

Validações executadas antes de seguir para a modelagem:

- **contagem de linhas** — a integração tem exatamente o total do manifesto (3.453.144) e
  nenhum `ride_id` repetido entre as partes;
- **perfil de qualidade** — a base curada não tem nenhuma célula vazia, toda duração está
  entre 1 min e 3 h e toda coordenada na área de operação (`assert` no notebook 02);
- **variáveis de uso** — nenhuma vazia, a hora fica sobre o círculo (sen² + cos² = 1) e o
  Memorial Day conta como dia não útil (`assert` com casos conhecidos no notebook 03);
- **efeito do log** — a assimetria da duração cai de 3,3 para −0,06 e a da distância de 2,1
  para 0,45.

## Tratamento de outliers

Os extremos de **duração** e **velocidade** que não são deslocamento (menos de 1 min, mais
de 3 h, mais de 40 km/h) foram **removidos** — 0,16% das viagens. As viagens longas mas
plausíveis (passeios de 40 minutos a 3 horas) foram **mantidas**: são um dos usos que o
projeto procura. O log de duração e distância impede que elas dominem a distância do
agrupamento.

## Reprodução

```bash
uv run invoke ingestao                        # data/raw
uv run invoke notebooks --de 02-ajustes-dados # data/processed
```
