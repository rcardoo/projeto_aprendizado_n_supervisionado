"""Gera a apresentação final em PDF (docs/apresentacoes/apresentacao-final.pdf).

Os números vêm dos arquivos que os notebooks gravaram (reports/05-avaliacao.json,
models/selecionado.json e as tabelas de reports/tables), e as figuras de docs/imagens: a
apresentação não tem número digitado à mão. Execute com `uv run invoke apresentacao`.
"""

from __future__ import annotations

import json
import textwrap

import matplotlib.image as mpimg
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.backends.backend_pdf import PdfPages

from src.config import CSV_DECIMAL, CSV_SEP, DOCS, IMAGENS, MODELO_SELECIONADO, REPORTS, TABLES

SAIDA = DOCS / "apresentacoes" / "apresentacao-final.pdf"
EQUIPE = [
    "José Ricardo Teixera Lages Sampaio (2651200)",
    "Gustavo de Oliveira Rocha (2650874)",
    "Dalton Linconl Saraiva Damasceno Lima (2650529)",
    "Pablo Magalhães Holanda (2650484)",
]
COR = "#1f3b57"


def _br(x: float, casas: int = 3) -> str:
    return f"{x:.{casas}f}".replace(".", ",")


def _tabela(fase: str, nome: str, **kw) -> pd.DataFrame:
    return pd.read_csv(TABLES / fase / f"{nome}.csv", sep=CSV_SEP, decimal=CSV_DECIMAL, **kw)


def _slide(pdf: PdfPages, titulo: str, topicos: list[str] | None = None, figura: str | None = None):
    fig = plt.figure(figsize=(13.33, 7.5))
    fig.text(0.04, 0.93, titulo, fontsize=24, weight="bold", color=COR, va="top")
    fig.add_artist(plt.Line2D([0.04, 0.96], [0.86, 0.86], color=COR, lw=1.5))
    largura_texto = 0.42 if figura else 0.92
    if topicos:
        y = 0.80
        for t in topicos:
            linhas = textwrap.wrap(t, 52 if figura else 110)
            fig.text(0.05, y, "•  " + linhas[0], fontsize=14, va="top")
            for linha in linhas[1:]:
                y -= 0.045
                fig.text(0.075, y, linha, fontsize=14, va="top")
            y -= 0.075
    if figura:
        x0 = 0.04 + largura_texto + 0.02 if topicos else 0.05
        ax = fig.add_axes([x0, 0.05, 0.95 - x0, 0.78])
        ax.imshow(mpimg.imread(IMAGENS / figura))
        ax.axis("off")
    pdf.savefig(fig)
    plt.close(fig)


def gerar() -> None:
    av = json.loads((REPORTS / "05-avaliacao.json").read_text(encoding="utf-8"))
    sel = json.loads(MODELO_SELECIONADO.read_text(encoding="utf-8"))
    melhor = _tabela("modelagem", "melhor-por-algoritmo")
    criterios = _tabela("avaliacao", "criterios")
    alvo = _tabela("avaliacao", "p3-estacoes-alvo-assinatura")
    alvo = alvo[~alvo["entorno_central_park"].astype(bool)].head(3)
    manha = _tabela("avaliacao", "redistribuicao-manha-dia-util").head(3)
    impacto = _tabela("avaliacao", "impacto-resumo").set_index("indicador")["valor"]
    tipos = av["tipos"]

    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    with PdfPages(SAIDA) as pdf:
        fig = plt.figure(figsize=(13.33, 7.5))
        fig.patch.set_facecolor(COR)
        fig.text(0.06, 0.70, "Tipos de uso da Citi Bike", fontsize=40, weight="bold", color="white")
        fig.text(
            0.06,
            0.62,
            "Que tipos de uso existem, e onde e quando cada um acontece? — maio de 2023",
            fontsize=18,
            color="white",
        )
        for i, nome in enumerate(EQUIPE):
            fig.text(0.06, 0.45 - i * 0.05, nome, fontsize=15, color="white")
        fig.text(
            0.06, 0.10, "CRISP-DM · projeto no template da disciplina", fontsize=13, color="#c8d6e5"
        )
        pdf.savefig(fig, facecolor=fig.get_facecolor())
        plt.close(fig)

        _slide(
            pdf,
            "O problema",
            [
                "A operadora trata todas as viagens como iguais, mas há usos muito diferentes: ida ao "
                "trabalho no pico, passeio de fim de semana, trajeto curto de última milha.",
                "Operações manda caminhões sem saber o padrão; Marketing oferece assinatura a todo casual "
                "por igual; Expansão não sabe que uso cada área gera.",
                "Pergunta: que tipos de uso existem, e onde e quando cada um acontece?",
            ],
        )
        _slide(
            pdf,
            "Os dados — e o achado que mudou a base",
            [
                "Citi Bike System Data, maio de 2023: 3.453.144 viagens em 4 arquivos CSV.",
                "As partes NÃO são intervalos de tempo: são cortadas pela estação de destino. Uma parte "
                "sozinha mostra estações sem nenhuma chegada e um saldo falso.",
                "Integramos as 4 partes (conferidas por SHA-256) e limpamos 0,39% das viagens.",
            ],
            "eda/particao-origens-destinos.png",
        )
        _slide(
            pdf,
            "Análise exploratória: os usos já aparecem",
            [
                "Dia útil: duas manchas de viagens curtas nos picos de 8h e 17–18h.",
                "Fim de semana: uma mancha larga de viagens longas à tarde.",
                "Nem a hora sozinha nem a duração sozinha separam os usos: é a combinação.",
            ],
            "eda/multivariada-hora-duracao-dia.png",
        )
        _slide(
            pdf,
            "Preparação: 5 variáveis de uso",
            [
                "Quando: hora em seno e cosseno (23h e 0h vizinhas) e dia não útil (inclui o Memorial Day).",
                "Quanto: log da duração e log(1 + km) da distância, pela cauda longa.",
                "member_casual fica FORA do modelo (vazamento de rótulo): só descreve os grupos depois.",
            ],
            "preparacao/log-duracao-distancia.png",
        )
        linhas = [
            f"{r.algoritmo}: silhueta {_br(r.silhueta)} (k = {r.k})" for r in melhor.itertuples()
        ]
        _slide(
            pdf,
            f"Modelagem: {sel['configuracoes_testadas']} configurações de 4 algoritmos",
            [
                "Regra declarada antes: 4 a 8 grupos, o menor com ≥ 3%, nenhum com > 60%; vence a maior silhueta.",
                *linhas,
            ],
            "modelagem/silhueta-por-k.png",
        )
        _slide(
            pdf,
            f"Os {sel['k']} tipos de uso",
            [
                f"{letra} · {t['nome']}: {t['participacao']:.0%} das viagens, {t['pct_membros']:.0%} membros"
                for letra, t in tipos.items()
            ],
            "avaliacao/p1-participacao.png",
        )
        _slide(pdf, "Quando cada uso acontece", None, "modelagem/uso-por-hora.png")
        _slide(
            pdf,
            "Redistribuição: o saldo do pico por estação",
            [
                "Saldo = chegadas − saídas por dia útil na faixa horária.",
                *[
                    f"{r.estacao}: {r.saldo_por_dia:+.0f} bicicletas por manhã"
                    for r in manha.itertuples()
                ],
                "Ressalva: é saldo de viagens, não ocupação de docas (falta o feed GBFS).",
            ],
            "avaliacao/redistribuicao-mapa.png",
        )
        _slide(
            pdf,
            "Assinatura: casuais que já usam como membros",
            [
                f"{_br(av['pct_casual_em_uso_membro'] * 100, 1)}% das viagens de casuais caem em usos de membro "
                f"({av['viagens_casuais_em_uso_membro']:,} de {av['viagens_casuais']:,}).".replace(
                    ",", "."
                ),
                "Estações-alvo (fora do entorno do Central Park, onde há mais turistas):",
                *[
                    f"{r.estacao}: {r.viagens_casuais_em_uso_de_membro:.0f} viagens"
                    for r in alvo.itertuples()
                ],
            ],
        )
        _slide(
            pdf,
            "Expansão: o uso predominante por estação",
            None,
            "avaliacao/mapa-uso-por-estacao.png",
        )
        criticos = criterios[criterios["critico"].astype(bool)]
        _slide(
            pdf,
            "Avaliação e impacto",
            [
                f"Critérios atendidos: {av['criterios_atendidos']} de {av['criterios_total']} "
                f"(críticos: {av['criticos_atendidos']} de {av['criticos_total']}).",
                f"Silhueta {_br(av['silhueta'])} · estabilidade ARI {_br(av['ari_medio'])} · viagem nova "
                f"classificada igual em {_br(av['acuracia'] * 100, 1)}%.",
                f"Rotas de pico dirigidas: {impacto.iloc[1]} h de caminhão por dia útil, US$ {impacto.iloc[2]} "
                f"por ano, preservando até US$ {impacto.iloc[3]} em viagens.",
                f"Campanha dirigida (cenário base): {impacto.iloc[5]} convertidos, US$ {impacto.iloc[6]} por ano.",
                f"Decisão: {av['decisao'].upper()}." if len(criticos) else "",
            ],
        )
        _slide(
            pdf,
            "Implantação e monitoramento",
            [
                "Aplicação Streamlit: tipos de uso, redistribuição, assinatura, expansão, classificação de "
                "uma viagem e de um arquivo inteiro.",
                "Pipeline mensal: invoke ingestao + invoke notebooks; PSI contra a linha de base de maio "
                "(atenção ≥ 0,10; reavaliar ≥ 0,25).",
                "Implantação em janelas: sombra (30 dias), piloto dirigido (60 dias), escala.",
            ],
            "implantacao/fronteira.png",
        )
        _slide(
            pdf,
            "Limitações e lições aprendidas",
            [
                "Saldo de viagens ≠ ocupação de docas; viagens ≠ pessoas; só um mês (maio).",
                "Conferir a base antes de acreditar no nome do arquivo: 'parte 1' não era a 1ª quinzena.",
                "Declarar a regra de escolha antes de ver o resultado, e comparar técnicas de famílias diferentes.",
                "Manter o rótulo de negócio fora do modelo é o que permite usá-lo como resposta.",
            ],
        )
    print(SAIDA)


if __name__ == "__main__":
    gerar()
