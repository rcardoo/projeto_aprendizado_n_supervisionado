"""A aplicação Streamlit abre sem erro e classifica a viagem padrão (segunda, 8h15, 6 min)."""

import pytest

from src.config import IMPLANTACAO, REPORTS


@pytest.mark.skipif(
    not (IMPLANTACAO.exists() and (REPORTS / "05-avaliacao.json").exists()),
    reason="rode os notebooks 00 a 06 antes",
)
def test_app_abre_sem_erro():
    from streamlit.testing.v1 import AppTest

    app = AppTest.from_file("src/deployment/app.py", default_timeout=120).run()
    assert not app.exception
    assert app.title[0].value == "Tipos de uso da Citi Bike — maio de 2023"
    assert " · " in app.metric[-1].value  # "letra · nome" do tipo de uso
