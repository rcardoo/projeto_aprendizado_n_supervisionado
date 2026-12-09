"""Configuração central do projeto.

Concentra caminhos, semente, limites geográficos e as metas do Canvas do Problema,
para que notebooks, testes e a aplicação Streamlit usem exatamente os mesmos valores.
Nenhum outro módulo deve montar caminho na mão.
"""

from __future__ import annotations

from pathlib import Path

# --------------------------------------------------------------------------- #
# Caminhos
# --------------------------------------------------------------------------- #

RAIZ = Path(__file__).resolve().parents[1]

DATA = RAIZ / "data"
DATA_RAW = DATA / "raw"
DATA_PROCESSED = DATA / "processed"
DATA_EXTERNAL = DATA / "external"

MODELS = RAIZ / "models"
REPORTS = RAIZ / "reports"
TABLES = REPORTS / "tables"
REFERENCES = RAIZ / "references"
DOCS = RAIZ / "docs"
# Figuras ficam abaixo de docs/ porque o MkDocs só publica o que está lá dentro.
IMAGENS = DOCS / "imagens"

# --------------------------------------------------------------------------- #
# Fonte dos dados
# --------------------------------------------------------------------------- #

#: Citi Bike System Data. O ano de 2023 é publicado num zip anual (~1,6 GB) que contém um zip
#: por mês; o de maio traz 4 partes em CSV.
URL_ORIGEM = "https://s3.amazonaws.com/tripdata/2023-citibike-tripdata.zip"
ZIP_DO_MES = "2023-citibike-tripdata/202305-citibike-tripdata.zip"
ARQUIVOS_BRUTOS = [DATA_RAW / f"202305-citibike-tripdata_{i}.csv" for i in range(1, 5)]
MANIFESTO = DATA_RAW / "manifesto_carga.json"

#: Conferência da carga: SHA-256 e número de viagens de cada parte, apurados em 07/12/2026.
#: Se o Citi Bike republicar o mês, a ingestão acusa a diferença em vez de seguir em silêncio.
PARTES_ESPERADAS = {
    "202305-citibike-tripdata_1.csv": (
        "2238d0e9408f1615d8a4267d98261089611f1b1a05ade217e9070db94c799233",
        1_000_000,
    ),
    "202305-citibike-tripdata_2.csv": (
        "d07ae566557fe2a1f6cfa0db893d633289d4ff177a0ebc6660f13189bc1b7bbc",
        1_000_000,
    ),
    "202305-citibike-tripdata_3.csv": (
        "407770514817b1c3af62ef6d6df8a3b201e92a90eceac54f5ed5f152d4b792c9",
        1_000_000,
    ),
    "202305-citibike-tripdata_4.csv": (
        "3696c686373880ab67ff741673caf1ea38aa401ddd489845a92de17f27eb849c",
        453_144,
    ),
}

#: Colunas de identificador de estação vêm como "6364.10": lidas como número perdem o zero
#: final e deixam de casar com a mesma estação escrita como texto.
DTYPES_BRUTO = {"start_station_id": str, "end_station_id": str}
COLS_DATA = ["started_at", "ended_at"]

VIAGENS_TRATADAS = DATA_PROCESSED / "viagens_tratadas.parquet"
#: Base preparada: as variáveis de uso (sem escala) e as colunas reservadas para o perfil.
VIAGENS_PREPARADAS = DATA_PROCESSED / "viagens_preparadas.parquet"
#: Tipo de uso de cada viagem (ride_id não é guardado: a ordem é a da base preparada).
SEGMENTOS = DATA_PROCESSED / "segmentos.parquet"

MODELO_AGRUPAMENTO = MODELS / "agrupamento.joblib"  # pipeline: padronização + k-means
MODELO_SELECIONADO = MODELS / "selecionado.json"
IMPLANTACAO = MODELS / "implantacao.json"
LINHA_DE_BASE = MODELS / "linha_de_base.json"

#: As 5 variáveis que definem o tipo de uso (notebook 03). A ordem é a do modelo.
VARIAVEIS_USO = ["fim_de_semana", "hora_sin", "hora_cos", "log_duracao", "log_distancia"]
#: Colunas que NÃO entram no agrupamento e servem para descrever os tipos de uso depois.
#: member_casual fica fora para não haver vazamento de rótulo (Canvas, seção 5).
RESERVADAS = [
    "member_casual",
    "rideable_type",
    "start_station_name",
    "end_station_name",
    "start_lat",
    "start_lng",
    "end_lat",
    "end_lng",
]

# --------------------------------------------------------------------------- #
# Reprodutibilidade e formato das tabelas
# --------------------------------------------------------------------------- #

SEMENTE = 42
#: Separador e decimal das tabelas exportadas (abrem direto no Excel em pt-BR).
CSV_SEP = ";"
CSV_DECIMAL = ","

# --------------------------------------------------------------------------- #
# Regras de negócio e de limpeza (Canvas do Problema e notebook 01)
# --------------------------------------------------------------------------- #

#: Área de operação do Citi Bike (Nova York e Jersey City).
LAT_MIN, LAT_MAX = 40.4, 41.0
LNG_MIN, LNG_MAX = -74.3, -73.6

#: Origem da projeção em km: Empire State Building.
LAT_REF, LNG_REF = 40.7484, -73.9857

#: Menos de 1 minuto é desistência; mais de 3 horas é falha de devolução, não um tipo de uso.
DURACAO_MIN_MIN = 1.0
DURACAO_MAX_MIN = 3 * 60

#: Acima de 40 km/h em linha reta uma bicicleta não anda: é coordenada errada.
VELOCIDADE_MAX_KMH = 40.0

#: Estações de oficina e depósito: não são pontos de uso do público. Lista explícita, e não
#: padrão de texto, porque "Morgan" também é nome de avenida no Brooklyn (Morgan Ave & ...).
ESTACOES_OPERACIONAIS = (
    "190 Morgan",
    "Morgan Bike Mechanics",
    "Morgan Loading Docks",
    "Morgan Warehouse Monolith",
    "Shop Morgan",
)

#: Faixas de pico usadas no saldo de redistribuição (hora de início, dia útil).
PICO_MANHA = (7, 10)  # 7h00 a 9h59
PICO_TARDE = (16, 19)  # 16h00 a 18h59

# --------------------------------------------------------------------------- #
# Metas do Canvas do Problema (seções 4 e 6) e regra de admissão da modelagem
# --------------------------------------------------------------------------- #

K_VARREDURA = [4, 5, 6, 7, 8]  # número de tipos de uso testados
GRUPOS_MIN, GRUPOS_MAX = 3, 8  # critério de aceite: tipos de uso que o negócio opera
MENOR_GRUPO_MIN = 0.03  # o menor tipo de uso tem ao menos 3% das viagens
MAIOR_GRUPO_MAX = 0.60  # admissão: um grupo com mais de 60% não segmenta
SILHUETA_MIN = 0.25
ARI_MIN = 0.80  # estabilidade entre reamostras
RAZAO_MEMBROS_MIN = 1.3  # maior / menor fatia de membros entre os tipos de uso
ALFA = 0.05
ACURACIA_MIN = 0.85  # viagem nova classificada no mesmo tipo de uso
AMOSTRA_COMPARACAO = 300_000  # viagens usadas para comparar os algoritmos
AMOSTRA_SILHUETA = 10_000  # a silhueta é quadrática: medida numa amostra fixa
CORTE_FRONTEIRA = 0.9  # distância ao 1º centro / distância ao 2º acima disso = revisar

# --------------------------------------------------------------------------- #
# Premissas do impacto financeiro (notebook 05). Valores de referência, ajustáveis pela
# operação; o notebook mostra a sensibilidade a cada um.
# --------------------------------------------------------------------------- #

PRECO_ANUIDADE_USD = 205.0  # assinatura anual do Citi Bike (referência 2023)
PRECO_VIAGEM_AVULSA_USD = 4.49  # viagem avulsa de até 30 min (referência 2023)
VIAGENS_POR_CASUAL_MES = 3.0  # viagens de um casual no mês (a base não identifica pessoas)
CONVERSAO_CAMPANHA = 0.05  # meta do Canvas: +5% de conversão na campanha dirigida
CAPACIDADE_CAMINHAO = 30  # bicicletas por viagem de caminhão
CUSTO_HORA_CAMINHAO_USD = 60.0  # motorista + veículo
PARADAS_POR_HORA = 3  # paradas de recolhimento ou reposição por hora de caminhão
DIAS_UTEIS_ANO = 250
