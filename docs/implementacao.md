# Implementação

Um resultado só é útil quando quem decide consegue acessá-lo. Esta página descreve **como a
entrega chega ao usuário**, como ela é mantida em funcionamento e como o projeto é encerrado.
A preparação e a conferência estão em `notebooks/06-implantacao.ipynb`.

## Plano de implantação

Cada área recebe a resposta da sua pergunta, na forma em que vai usá-la. Uma **aplicação
Streamlit** (`src/deployment/app.py`, `uv run invoke app`) reúne tudo, com uma aba por área, e
as listas saem em CSV para quem monta rotas e campanhas.

| Entrega | Consumidor | Meio | Frequência |
|:---|:---|:---|:---|
| Tipos de uso e quando acontecem | Operações, Marketing, Expansão | aplicação, aba *Tipos de uso*, e este site | mensal |
| Saldo por estação no pico, com o uso predominante | Operações / rebalanceamento | aplicação, aba *Redistribuição* (CSV) | mensal |
| Estações com casuais de perfil membro | Marketing / CRM | aplicação, aba *Assinatura* (CSV) | mensal |
| Mapa do uso predominante por estação | Planejamento / Expansão | aplicação, aba *Expansão* | mensal |
| Tipo de uso de uma viagem | analista da operação | aplicação, aba *Classificar* | sob demanda |
| Arquivo de viagens classificado, com linhas inválidas marcadas | analista da operação | aplicação, aba *Lote* (CSV) | a cada carga |
| Monitoramento (PSI) | analista da operação | notebook 06, seção 5 | mensal |
| Relatório final e apresentação | diretorias de Operações, Marketing e Expansão | `docs/relatorio-final.md`, `docs/apresentacoes/apresentacao-final.pdf` | por versão |

```mermaid
flowchart LR
    A["mês novo no S3<br/>Citi Bike System Data"] --> B["invoke ingestao<br/>+ invoke notebooks"]
    B --> C["modelo, tipos de uso,<br/>tabelas, linha de base, PSI"]
    C --> D["aplicação Streamlit<br/>Operações, Marketing, Expansão"]
```

A atualização é disparada **manualmente uma vez por mês**, quando o Citi Bike publica o mês
anterior: `uv run invoke ingestao` (com as constantes do mês novo em `src/config.py`) e
`uv run invoke notebooks`. A aplicação lê só os arquivos que o pipeline gravou — não há
passo manual entre o notebook e o que o usuário vê.

### Implantação em janelas

O resultado entra na operação aos poucos, para que um erro custe pouco:

| Janela | Período | Escopo | Critério para avançar | Retorno se der errado |
|:---|:---|:---|:---|:---|
| Sombra | D+0 a D+30 | todas as viagens classificadas; **nenhuma ação muda** — a operação só compara as listas com o que já faz | 100% das viagens válidas classificadas; % de fronteira estável; PSI < 0,10 | nada a desfazer |
| Piloto dirigido | D+31 a D+90 | rotas de pico dirigidas pelo saldo nas 20 estações de maior desequilíbrio; campanha de assinatura só nas estações-alvo fora do Central Park | menos estações vazias/cheias no pico que no grupo de controle; conversão da campanha dirigida acima da geral | voltar às rotas e à campanha anteriores |
| Escala | a partir de D+91 | toda a rede e todas as campanhas | metas do Canvas (−15% de estações vazias/cheias; +5% de conversão) | voltar ao piloto |

### Como uma viagem é classificada

`src/model/uso.py` (uma viagem) e `src/deployment/lote.py` (um arquivo):

1. linha inválida (data vazia, sem coordenada, duração fora de 1 min a 3 h, mais de
   40 km/h) → sai **sem tipo de uso e com o motivo**, sem derrubar o lote;
2. as 5 variáveis de uso são construídas pela mesma função do treino (`construir_variaveis`);
3. o pipeline padroniza e o k-means atribui o centro mais próximo; a letra e o nome vêm de
   `models/implantacao.json`;
4. razão entre a distância ao 1º e ao 2º centro acima de 0,9 → **revisar** (viagem de
   fronteira).

O notebook 06 confere que a função de implantação reclassifica a base inteira **exatamente**
como o modelo (concordância de 100%).

![Razão de fronteira](imagens/implantacao/fronteira.png)

## Monitoramento e manutenção

A cada mês novo, a seção 5 do notebook 06 compara o mês com a linha de base de maio de 2023
(`models/linha_de_base.json`).

| O que monitorar | Como | Periodicidade | Ação se desviar |
|:---|:---|:---|:---|
| Execução da carga | `invoke ingestao` termina sem erro e grava o manifesto | mensal | conferir se o Citi Bike mudou o formato ou o endereço |
| Volumetria | viagens do mês contra o mesmo mês do ano anterior e o anterior | mensal | queda > 30% sem explicação sazonal = falha de origem |
| Qualidade | % de linhas inválidas no lote (0,39% em maio) | mensal | acima de 1%: revisar as regras do notebook 02 |
| Mistura de tipos de uso | **PSI** da participação de cada tipo contra a linha de base | mensal | ≥ 0,10 atenção; ≥ 0,25 reavaliar os tipos de uso |
| Causa do desvio | PSI de cada variável de uso, em decis | mensal | aponta se mudou a hora, a duração ou a distância |
| Viagens de fronteira | % marcado para revisar contra a linha de base | mensal | subir 5 pontos: os centros não representam mais a base |

Quando algo falha, quem é acionado é o **analista de dados da operação**, que avisa Operações
e Marketing. Enquanto o problema não é resolvido, a classificação vigente permanece, as rotas
voltam ao plano anterior e, no lote, a linha com erro sai sem tipo de uso e com o motivo.

### Retreinamento

O modelo é retreinado (notebooks 03 a 06) quando **qualquer** gatilho dispara:

- PSI ≥ 0,25 na mistura de tipos de uso;
- as viagens de fronteira passam de 5 pontos acima da linha de base;
- calendário: ao menos uma vez por semestre (o padrão de inverno e de férias é outro).

Para reproduzir o treino basta `uv sync` e `uv run invoke notebooks --de 03-preparacao`: a
semente (42) e todos os parâmetros estão em `src/config.py`, e o notebook 04-0 confere que o
ajuste é reprodutível.

| Ação | Responsável | Prazo |
|:---|:---|:---|
| Publicar a aplicação, as listas e o relatório | Pablo Magalhães Holanda | 07/12/2026 (feito) |
| Rodar o pipeline e o monitoramento a cada mês novo | Pablo Magalhães Holanda | mensal |
| Retreinar o modelo (gatilho ou calendário) | Dalton Linconl Saraiva Damasceno Lima | semestral; próximo em 06/2027 |
| Revisar as regras de limpeza quando a qualidade cair | José Ricardo Teixera Lages Sampaio · Gustavo de Oliveira Rocha | quando disparar |

## Relatório final

| Artefato | Local |
|:---|:---|
| Relatório final | [`docs/relatorio-final.md`](relatorio-final.md) |
| Avaliação em JSON | `reports/05-avaliacao.json` |
| Apresentação | `docs/apresentacoes/apresentacao-final.pdf` (`uv run invoke apresentacao`) |

## Revisão do projeto

- **O que deu certo** — o Canvas com metas numéricas antes da modelagem tornou a avaliação
  objetiva; a regra de admissão declarada antes evitou escolher o algoritmo pelo resultado;
  comparar quatro algoritmos de três famílias mostrou que a escolha não dependia de um só;
  conferir cada etapa com `assert` pegou a partição dos arquivos.
- **O que poderia ter sido melhor** — a primeira hipótese sobre a base (a parte 1 seria a
  primeira quinzena) foi aceita sem conferir; o cruzamento de origens e destinos por estação
  deveria ser o primeiro passo de qualquer análise de fluxo.
- **O que fazer diferente** — pedir o feed de ocupação das docas (GBFS) desde o início, para
  medir o que a meta de negócio pede (estações vazias e cheias), e não só o saldo de viagens.

Após o encerramento: **Pablo** mantém a aplicação, o repositório e o pipeline mensal;
**Dalton**, o modelo e o retreino. Os dados são públicos (sem controle de acesso).
