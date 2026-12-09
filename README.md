# Tipos de uso da Citi Bike — maio de 2023

O Citi Bike, sistema de bicicletas compartilhadas de Nova York, trata todas as viagens como
iguais — mas ida ao trabalho, trajeto de última milha e passeio de fim de semana pedem
decisões diferentes. Este projeto aplica o **CRISP-DM** às **3,44 milhões de viagens de maio
de 2023** para responder: **que tipos de uso da bicicleta existem, e onde e quando cada um
acontece?** — para Operações (redistribuição), Marketing (assinatura) e Expansão.

**Resultado:** 8 tipos de uso (K-Means, escolhido entre 40 configurações de 4 algoritmos). As
estações de escritório enchem de manhã e esvaziam à tarde (até 118 bicicletas por dia útil);
41% das viagens de casuais seguem o padrão dos membros (≈ 4,6 mil assinantes e US$ 0,9
milhão por ano no cenário base). **12 de 12 critérios de sucesso atendidos.** Relatório
completo em [`docs/relatorio-final.md`](docs/relatorio-final.md); apresentação em
`docs/apresentacoes/apresentacao-final.pdf`.

![Quando cada tipo de uso acontece](docs/imagens/modelagem/uso-por-hora.png)

## Objetivos e resultados chave

- **O1 — Planejar a redistribuição pelo tipo de uso (Operações)**
    - KR1: 3 a 8 tipos, o menor com ≥ 3% das viagens → **8 tipos, menor com 8,7%**
    - KR2: silhueta ≥ 0,25 e ARI ≥ 0,80 entre reajustes → **0,277 e 0,965**
    - KR3: viagem nova classificada igual em ≥ 85% → **98,3%**
    - KR4: saldo por estação nos picos de dia útil → **1.831 estações de manhã, 1.848 à tarde**
- **O2 — Achar casuais com perfil de membro (Marketing)**
    - KR1: `member_casual`, fora do modelo, distingue os tipos (razão ≥ 1,3; p < 0,05) → **razão 1,51; p < 0,001**
    - KR2: % de viagens de casuais em usos de membro → **41,1%**, com a lista de estações-alvo
- **O3 — Conhecer o uso predominante de cada estação (Expansão)**
    - KR1: mapa e perfil de uso → **1.820 estações**

## Conteúdo

| Notebook | O que faz |
|:---|:---|
| `00-dicionario-dados` | dicionário das colunas da origem e das derivadas → `references/dicionario-de-dados.md` |
| `01-analise-exploratoria` | EDA: análises iniciais e partição dos arquivos, univariada, bivariada, multivariada, ausentes, outliers, correlação, seleção |
| `02-ajustes-dados` | integração das 4 partes e regras de limpeza → `data/processed/viagens_tratadas.parquet` |
| `03-preparacao` | 5 variáveis de uso → `data/processed/viagens_preparadas.parquet` |
| `04-0-modelagem-cluster` | 40 configurações de 4 algoritmos, regra de admissão, escolha pela silhueta → `models/agrupamento.joblib` |
| `04-1-modelagem-cotovelo` | conferência do número de grupos pelo cotovelo |
| `05-avaliacao` | critérios, respostas às 3 áreas, impacto operacional e financeiro → `reports/05-avaliacao.json` |
| `06-implantacao` | classificação de viagem e de arquivo, fronteira, linha de base e PSI |

Código de apoio em `src/` (ingestão, variáveis de uso, classificação, lote, monitoramento,
apresentação) e aplicação Streamlit em `src/deployment/app.py`. Cada figura fica em
`docs/imagens/<fase>/` e a tabela que a originou em `reports/tables/<fase>/` (CSV com `;` e
vírgula decimal). A documentação por fase do CRISP-DM está em `docs/` (site MkDocs).

## Utilização

Requer o [uv](https://docs.astral.sh/uv/getting-started/installation/). A versão do Python
está fixada em [`.python-version`](.python-version).

```bash
uv sync                      # cria o ambiente e instala as dependências (uv.lock)
uv run pre-commit install    # hooks: ruff + nbstripout

uv run invoke ingestao       # confere (ou baixa) as 4 partes de maio/2023 em data/raw
uv run invoke notebooks      # executa os notebooks 00 a 06 em ordem
uv run invoke notebooks --de 03-preparacao   # recomeça de um notebook

uv run invoke app            # aplicação Streamlit: tipos de uso, redistribuição, assinatura, expansão
uv run invoke apresentacao   # gera docs/apresentacoes/apresentacao-final.pdf
uv run invoke docs           # site da documentação em http://127.0.0.1:8000
uv run invoke test           # testes (pytest)
uv run invoke lint           # ruff
```

Os dados brutos (~780 MB) não são versionados: `invoke ingestao` baixa o zip anual de 2023
do [Citi Bike System Data](https://citibikenyc.com/system-data), extrai as quatro partes de
maio e confere o SHA-256 de cada uma. Se as partes já estiverem em `data/raw`, só confere.

## Desenvolvedores

| Nome | Matrícula | Papel |
|:---|:---|:---|
| José Ricardo Teixera Lages Sampaio | 2651200 | explorar e tratar os dados |
| Gustavo de Oliveira Rocha | 2650874 | explorar e tratar os dados |
| Dalton Linconl Saraiva Damasceno Lima | 2650529 | treinamento e avaliação |
| Pablo Magalhães Holanda | 2650484 | implementação |

## Organização de diretórios

```
.
├── .github/                # Templates de issues/PRs e CODEOWNERS
├── data/                   # Diretório contendo todos os arquivos de dados (Geralmente está no git ignore ou git LFS)
│   ├── external/           # Arquivos de dados de fontes externas
│   ├── processed/          # Arquivos de dados processados
│   └── raw/                # Arquivos de dados originais, imutáveis
├── docs/                   # Documentação do projeto publicada com o MkDocs
├── models/                 # Modelos treinados e serializados, predições ou resumos de modelos
├── notebooks/              # Diretório contendo todos os notebooks utilizados nos passos
├── references/             # Dicionários de dados, manuais e todo o material exploratório
├── reports/                # Análises geradas como html, latex, etc
│   └── figures/            # Imagens utilizadas nas análises
├── src/                    # Código fonte utilizado nesse projeto
│   ├── data/               # Classes e funções utilizadas para download e processamento de dados
│   ├── deployment/         # Classes e funções utilizadas para implantação do modelo
│   └── model/              # Classes e funções utilizadas para modelagem
├── tests/                  # Testes automatizados executados com o pytest
├── .pre-commit-config.yaml # Hooks de qualidade executados antes de cada commit (ruff, nbstripout)
├── .python-version         # Versão do Python utilizada pelo uv para criar o ambiente
├── LICENSE                 # Licença do projeto
├── mkdocs.yml              # Configuração do site de documentação
├── pyproject.toml          # Arquivo de dependências para reprodução do projeto
├── uv.lock                 # Arquivo com subdependências do projeto principal (lockfile do uv)
├── README.md               # Informações gerais do projeto
└── tasks.py                # Arquivo com funções para criação de tarefas utilizadas pelo invoke

```
