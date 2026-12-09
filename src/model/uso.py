"""Variáveis de uso e classificação de viagens em tipos de uso.

As mesmas funções servem aos notebooks (03 a 06), à aplicação Streamlit e aos testes: a
viagem nova da aplicação passa exatamente pela transformação com que o modelo foi treinado.
"""

from __future__ import annotations

import json
from dataclasses import dataclass

import joblib
import numpy as np
import pandas as pd
from pandas.tseries.holiday import USFederalHolidayCalendar

from src.config import (
    CORTE_FRONTEIRA,
    IMPLANTACAO,
    MODELO_AGRUPAMENTO,
    VARIAVEIS_USO,
)


def dias_nao_uteis(datas: pd.Series) -> pd.Series:
    """1 para sábado, domingo ou feriado federal dos EUA (ex.: Memorial Day); 0 para dia útil."""
    datas = pd.to_datetime(datas)
    dia = datas.dt.normalize()
    feriados = USFederalHolidayCalendar().holidays(start=dia.min(), end=dia.max())
    return ((datas.dt.dayofweek >= 5) | dia.isin(feriados)).astype("int8")


def construir_variaveis(df: pd.DataFrame) -> pd.DataFrame:
    """Constrói as 5 variáveis de uso a partir de `started_at`, `duracao_min` e `distancia_km`.

    Devolve um DataFrame com o mesmo índice de `df` e as colunas de `VARIAVEIS_USO`.
    """
    inicio = pd.to_datetime(df["started_at"])
    hora = inicio.dt.hour + inicio.dt.minute / 60
    angulo = 2 * np.pi * hora / 24
    saida = pd.DataFrame(index=df.index)
    saida["fim_de_semana"] = dias_nao_uteis(inicio)
    saida["hora_sin"] = np.sin(angulo)
    saida["hora_cos"] = np.cos(angulo)
    saida["log_duracao"] = np.log(df["duracao_min"].astype(float))
    saida["log_distancia"] = np.log1p(df["distancia_km"].astype(float))
    return saida[VARIAVEIS_USO]


def periodo_do_dia(hora: float) -> str:
    """Período do dia de uma hora típica (média circular da hora de início)."""
    if 5 <= hora < 11:
        return "manhã"
    if 11 <= hora < 14:
        return "meio do dia"
    if 14 <= hora < 17.5:
        return "tarde"
    if 17.5 <= hora < 20:
        return "fim da tarde"
    return "noite"


def nomear_tipo(fim_de_semana: float, hora_mediana: float, duracao_mediana: float) -> str:
    """Nome de negócio a partir do perfil: quanto (duração), quando (dia) e a que hora.

    A regra é fixa e escrita antes de ver os grupos, para que o nome não seja escolhido a dedo
    e continue valendo se o modelo for retreinado.
    """
    if duracao_mediana < 8:
        quanto = "Trajeto curto"
    elif duracao_mediana < 15:
        quanto = "Trajeto médio"
    else:
        quanto = "Trajeto longo" if fim_de_semana < 0.5 else "Passeio"
    dia = "de fim de semana" if fim_de_semana >= 0.5 else "de dia útil"
    return f"{quanto} {dia}, {periodo_do_dia(hora_mediana)}"


@dataclass
class Classificacao:
    letra: str
    nome: str
    razao_fronteira: float  # distância ao centro mais próximo / ao segundo mais próximo
    revisar: bool


def carregar():
    """Carrega o pipeline (padronização + k-means) e os nomes dos tipos de uso."""
    # joblib usa pickle: só carrega o modelo que o próprio notebook 04 gravou em models/,
    # nunca um arquivo vindo de fora do projeto.
    modelo = joblib.load(MODELO_AGRUPAMENTO)
    info = json.loads(IMPLANTACAO.read_text(encoding="utf-8"))
    return modelo, info


def classificar_lote(variaveis: pd.DataFrame, modelo, info: dict) -> pd.DataFrame:
    """Classifica um lote de viagens já transformadas por `construir_variaveis`."""
    x = modelo.named_steps["escala"].transform(variaveis[VARIAVEIS_USO])
    dist = modelo.named_steps["agrupamento"].transform(x)
    ordem = np.sort(dist, axis=1)
    rotulo = dist.argmin(axis=1)
    letras = info["letras"]  # rótulo do algoritmo (texto) -> letra
    nomes = info["nomes"]  # letra -> nome
    letra = pd.Series(rotulo, index=variaveis.index).astype(str).map(letras)
    razao = ordem[:, 0] / np.maximum(ordem[:, 1], 1e-12)
    return pd.DataFrame(
        {
            "tipo_de_uso": letra,
            "nome": letra.map(nomes),
            "razao_fronteira": razao.round(3),
            "revisar": razao > info.get("corte_fronteira", CORTE_FRONTEIRA),
        },
        index=variaveis.index,
    )


def classificar(
    inicio, duracao_min: float, distancia_km: float, modelo, info: dict
) -> Classificacao:
    """Classifica uma viagem: quando começou, quanto durou e a distância em linha reta."""
    if duracao_min <= 0:
        raise ValueError("a duração precisa ser positiva")
    if distancia_km < 0:
        raise ValueError("a distância não pode ser negativa")
    viagem = pd.DataFrame(
        {
            "started_at": [pd.Timestamp(inicio)],
            "duracao_min": [duracao_min],
            "distancia_km": [distancia_km],
        }
    )
    linha = classificar_lote(construir_variaveis(viagem), modelo, info).iloc[0]
    return Classificacao(
        linha["tipo_de_uso"], linha["nome"], float(linha["razao_fronteira"]), bool(linha["revisar"])
    )
