"""Aplicação Streamlit: tipos de uso da Citi Bike.

Execute com `uv run invoke app` ou `uv run streamlit run src/deployment/app.py`.
Lê só o que o pipeline gravou (models, reports): rodar os notebooks de 00 a 06 antes.
"""

import datetime as dt
import json

import pandas as pd
import streamlit as st

from src.config import CSV_DECIMAL, CSV_SEP, IMAGENS, REPORTS, TABLES
from src.deployment.lote import classificar_arquivo
from src.model.uso import carregar, classificar


def tabela(nome: str, **kw) -> pd.DataFrame:
    return pd.read_csv(TABLES / "avaliacao" / f"{nome}.csv", sep=CSV_SEP, decimal=CSV_DECIMAL, **kw)


@st.cache_data
def dados():
    avaliacao = json.loads((REPORTS / "05-avaliacao.json").read_text(encoding="utf-8"))
    return {
        "avaliacao": avaliacao,
        "p1": tabela("p1-tipos-de-uso", index_col=0),
        "manha": tabela("redistribuicao-manha-dia-util"),
        "tarde": tabela("redistribuicao-tarde-dia-util"),
        "alvo": tabela("p3-estacoes-alvo-assinatura"),
        "perfil": tabela("perfil-de-uso-por-estacao"),
        "impacto": tabela("impacto-resumo"),
    }


@st.cache_resource
def modelo():
    return carregar()


def csv(df: pd.DataFrame) -> bytes:
    return df.to_csv(index=False, sep=CSV_SEP, decimal=CSV_DECIMAL).encode("utf-8-sig")


def main() -> None:
    st.set_page_config(page_title="Tipos de uso da Citi Bike", layout="wide")
    st.title("Tipos de uso da Citi Bike — maio de 2023")
    d = dados()
    pipeline, info = modelo()
    av = d["avaliacao"]
    st.caption(
        f"{info['algoritmo']} ({info['configuracao']}) · {av['k']} tipos de uso · "
        f"silhueta {av['silhueta']:.3f} · decisão da avaliação: {av['decisao']}"
    )

    abas = st.tabs(
        ["Tipos de uso", "Redistribuição", "Assinatura", "Expansão", "Classificar", "Lote"]
    )

    with abas[0]:
        p1 = d["p1"].copy()
        for col in ["participacao", "pct_membros", "pct_dia_nao_util"]:
            p1[col] = (p1[col] * 100).round(1)
        st.dataframe(
            p1[
                [
                    "nome",
                    "participacao",
                    "pct_dia_nao_util",
                    "hora_mediana",
                    "duracao_mediana_min",
                    "distancia_mediana_km",
                    "pct_membros",
                ]
            ].rename(
                columns={
                    "participacao": "% das viagens",
                    "pct_dia_nao_util": "% dia não útil",
                    "hora_mediana": "hora (mediana)",
                    "duracao_mediana_min": "duração (min)",
                    "distancia_mediana_km": "distância (km)",
                    "pct_membros": "% membros",
                }
            ),
            use_container_width=True,
        )
        figura = IMAGENS / "modelagem" / "uso-por-hora.png"
        if figura.exists():
            st.image(str(figura))

    with abas[1]:
        st.write(
            "Saldo = chegadas − saídas por dia útil na faixa. Negativo: a estação **esvazia** "
            "(reabastecer); positivo: **acumula** (recolher)."
        )
        faixa = st.radio("Faixa", ["Manhã (7h–10h)", "Tarde (16h–19h)"], horizontal=True)
        tab = d["manha"] if faixa.startswith("Manhã") else d["tarde"]
        n = st.slider("Estações", 10, 100, 20)
        st.dataframe(tab.head(n), use_container_width=True)
        st.download_button("Baixar a lista (CSV)", csv(tab), "redistribuicao.csv")
        st.info("Ressalva: é o saldo de viagens, não a ocupação das docas (feed GBFS).")

    with abas[2]:
        st.metric(
            "Viagens de casuais em usos de membro",
            f"{av['pct_casual_em_uso_membro']:.1%}",
            help=f"{av['viagens_casuais_em_uso_membro']:,} de {av['viagens_casuais']:,}".replace(
                ",", "."
            ),
        )
        sem_parque = st.checkbox("Excluir o entorno do Central Park (turistas)", value=True)
        alvo = d["alvo"]
        if sem_parque:
            alvo = alvo[~alvo["entorno_central_park"].astype(bool)]
        st.dataframe(alvo.head(30), use_container_width=True)
        st.download_button(
            "Baixar as estações-alvo (CSV)", csv(alvo), "estacoes-alvo-assinatura.csv"
        )

    with abas[3]:
        perfil = d["perfil"].rename(columns={"lng": "lon"})
        letras = sorted(info["nomes"])
        escolha = st.selectbox(
            "Uso predominante", ["todos"] + [f"{x} · {info['nomes'][x]}" for x in letras]
        )
        if escolha != "todos":
            perfil = perfil[perfil["uso_predominante"] == escolha[0]]
        st.map(perfil, latitude="lat", longitude="lon", size=20)
        st.dataframe(
            perfil[["estacao", "viagens", "uso_predominante", "fatia_dia_nao_util"]].sort_values(
                "viagens", ascending=False
            ),
            use_container_width=True,
        )

    with abas[4]:
        c1, c2, c3, c4 = st.columns(4)
        data = c1.date_input("Data", dt.date(2023, 6, 5))
        hora = c2.time_input("Hora de início", dt.time(8, 15))
        duracao = c3.number_input("Duração (min)", 1.0, 180.0, 6.0)
        distancia = c4.number_input("Distância em linha reta (km)", 0.0, 30.0, 1.2)
        res = classificar(dt.datetime.combine(data, hora), duracao, distancia, pipeline, info)
        st.metric("Tipo de uso", f"{res.letra} · {res.nome}")
        if res.revisar:
            st.warning(f"Viagem de fronteira (razão {res.razao_fronteira:.2f}): revisar.")

    with abas[5]:
        st.write(
            "Arquivo no formato do Citi Bike (started_at, ended_at, start_lat, start_lng, "
            "end_lat, end_lng)."
        )
        arquivo = st.file_uploader("CSV de viagens", type="csv")
        if arquivo is not None:
            saida = classificar_arquivo(pd.read_csv(arquivo), pipeline, info)
            st.write(saida["motivo"].replace("", "classificada").value_counts())
            st.dataframe(saida.head(200), use_container_width=True)
            st.download_button("Baixar classificado (CSV)", csv(saida), "viagens-classificadas.csv")

    with st.expander("Impacto estimado (premissas em src/config.py)"):
        st.table(d["impacto"])


main()
