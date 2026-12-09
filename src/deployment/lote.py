"""Classificação em lote de um arquivo de viagens no formato publicado pelo Citi Bike.

Aplica as mesmas regras de validade do notebook 02 (duração de 1 min a 3 h, velocidade até
40 km/h, as duas pontas com coordenada). Uma linha inválida não derruba o lote: sai sem
tipo de uso e com o motivo.
"""

from __future__ import annotations

import pandas as pd

from src.config import DURACAO_MAX_MIN, DURACAO_MIN_MIN, VELOCIDADE_MAX_KMH
from src.model.geo import haversine_km
from src.model.uso import classificar_lote, construir_variaveis

COLUNAS_MINIMAS = ["started_at", "ended_at", "start_lat", "start_lng", "end_lat", "end_lng"]


def classificar_arquivo(bruto: pd.DataFrame, modelo, info: dict) -> pd.DataFrame:
    """Devolve o arquivo com duração, distância, tipo de uso, nome, `revisar` e `motivo`."""
    faltando = [c for c in COLUNAS_MINIMAS if c not in bruto.columns]
    if faltando:
        raise ValueError(f"colunas obrigatórias ausentes: {', '.join(faltando)}")
    df = bruto.copy()
    df["started_at"] = pd.to_datetime(df["started_at"], errors="coerce")
    df["ended_at"] = pd.to_datetime(df["ended_at"], errors="coerce")
    df["duracao_min"] = (df["ended_at"] - df["started_at"]).dt.total_seconds() / 60
    df["distancia_km"] = haversine_km(
        df["start_lat"], df["start_lng"], df["end_lat"], df["end_lng"]
    )
    velocidade = df["distancia_km"] / (df["duracao_min"] / 60)

    motivo = pd.Series("", index=df.index)
    motivo[df["started_at"].isna() | df["ended_at"].isna()] = "data inválida"
    motivo[
        (motivo == "") & df[["start_lat", "start_lng", "end_lat", "end_lng"]].isna().any(axis=1)
    ] = "sem coordenada de origem ou destino"
    motivo[(motivo == "") & ~df["duracao_min"].between(DURACAO_MIN_MIN, DURACAO_MAX_MIN)] = (
        "duração fora de 1 min a 3 h"
    )
    motivo[(motivo == "") & (velocidade > VELOCIDADE_MAX_KMH)] = "velocidade acima de 40 km/h"
    df["motivo"] = motivo

    validas = df["motivo"] == ""
    df["tipo_de_uso"] = pd.NA
    df["nome"] = pd.NA
    df["revisar"] = pd.NA
    if validas.any():
        rotulo = classificar_lote(construir_variaveis(df[validas]), modelo, info)
        df.loc[validas, ["tipo_de_uso", "nome", "revisar"]] = rotulo[
            ["tipo_de_uso", "nome", "revisar"]
        ]
    return df
