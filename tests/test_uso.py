"""Variáveis de uso, nomes, classificação em lote e PSI."""

import numpy as np
import pandas as pd
import pytest

from src.config import IMPLANTACAO, MODELO_AGRUPAMENTO, VARIAVEIS_USO
from src.model.monitoramento import leitura_psi, psi
from src.model.uso import construir_variaveis, dias_nao_uteis, nomear_tipo

TEM_MODELO = MODELO_AGRUPAMENTO.exists() and IMPLANTACAO.exists()


def test_dias_nao_uteis_inclui_feriado():
    datas = pd.Series(pd.to_datetime(["2023-05-26", "2023-05-27", "2023-05-29", "2023-05-30"]))
    # sexta útil, sábado, Memorial Day (segunda), terça útil
    assert dias_nao_uteis(datas).tolist() == [0, 1, 1, 0]


def test_hora_ciclica_aproxima_meia_noite():
    v = construir_variaveis(
        pd.DataFrame(
            {
                "started_at": pd.to_datetime(
                    ["2023-05-02 23:50", "2023-05-02 00:10", "2023-05-02 12:00"]
                ),
                "duracao_min": [10.0, 10.0, 10.0],
                "distancia_km": [0.0, 1.0, 1.0],
            }
        )
    )
    assert list(v.columns) == VARIAVEIS_USO
    perto = np.hypot(*(v.iloc[0, 1:3] - v.iloc[1, 1:3]))
    longe = np.hypot(*(v.iloc[0, 1:3] - v.iloc[2, 1:3]))
    assert perto < 0.2 < longe
    assert v["log_distancia"].iloc[0] == 0  # ida e volta: log(1 + 0)


def test_nomear_tipo():
    assert nomear_tipo(0.0, 8.2, 6.0) == "Trajeto curto de dia útil, manhã"
    assert nomear_tipo(1.0, 14.5, 30.0) == "Passeio de fim de semana, tarde"
    assert nomear_tipo(0.0, 18.0, 20.0) == "Trajeto longo de dia útil, fim da tarde"
    assert nomear_tipo(1.0, 12.5, 7.0) == "Trajeto curto de fim de semana, meio do dia"


def test_psi():
    a = pd.Series({"A": 0.5, "B": 0.5})
    assert psi(a, a) == pytest.approx(0)
    assert leitura_psi(psi(a, pd.Series({"A": 0.9, "B": 0.1}))) != "estável"


@pytest.mark.skipif(not TEM_MODELO, reason="rode os notebooks 00 a 06 antes")
def test_classificacao_unitaria_igual_ao_lote():
    from src.model.uso import carregar, classificar, classificar_lote

    modelo, info = carregar()
    viagem = pd.DataFrame(
        {
            "started_at": [pd.Timestamp("2023-06-05 08:15")],
            "duracao_min": [6.0],
            "distancia_km": [1.2],
        }
    )
    lote = classificar_lote(construir_variaveis(viagem), modelo, info).iloc[0]
    unit = classificar("2023-06-05 08:15", 6.0, 1.2, modelo, info)
    assert unit.letra == lote["tipo_de_uso"] and unit.letra in info["nomes"]
    with pytest.raises(ValueError):
        classificar("2023-06-05 08:15", 0, 1.2, modelo, info)


@pytest.mark.skipif(not TEM_MODELO, reason="rode os notebooks 00 a 06 antes")
def test_lote_marca_linhas_invalidas():
    from src.deployment.lote import classificar_arquivo
    from src.model.uso import carregar

    modelo, info = carregar()
    bruto = pd.DataFrame(
        {
            "started_at": ["2023-06-05 08:00:00", "2023-06-05 08:00:00", "2023-06-05 08:00:00"],
            "ended_at": ["2023-06-05 08:10:00", "2023-06-05 08:00:20", "2023-06-05 08:10:00"],
            "start_lat": [40.75, 40.75, 40.75],
            "start_lng": [-73.99, -73.99, -73.99],
            "end_lat": [40.76, 40.76, np.nan],
            "end_lng": [-73.98, -73.98, -73.98],
        }
    )
    saida = classificar_arquivo(bruto, modelo, info)
    assert saida["motivo"].tolist() == [
        "",
        "duração fora de 1 min a 3 h",
        "sem coordenada de origem ou destino",
    ]
    assert pd.notna(saida.loc[0, "tipo_de_uso"]) and saida.loc[1:, "tipo_de_uso"].isna().all()
