# Critérios de sucesso

O sucesso do projeto é dado à completude dos objetivos de negócio definidos a seguir. Cada
objetivo está descrito no formato de história de usuário (**Como** / **Quero** / **Para** /
**Objetivo**), acompanhado dos respectivos critérios de aceite.

## Visão geral

A pergunta do projeto — **que tipos de uso da bicicleta existem, e onde e quando cada um
acontece?** — é respondida para três áreas:

| # | Objetivo de negócio | Solicitante (papel) | Entrega principal |
|:-:|:---|:---|:---|
| 1 | Planejar a redistribuição pelo tipo de uso de cada estação no pico | Coordenação de Operações | tipos de uso e saldo por estação no pico (notebooks 04-0 e 05) |
| 2 | Achar os casuais que já usam a bicicleta como membros | Marketing / CRM | % de casuais em usos de membro e estações-alvo (notebook 05) |
| 3 | Conhecer o uso predominante de cada estação | Planejamento / Expansão | mapa e perfil de uso por estação (notebook 05) |

---

## 1. Redistribuição pelo tipo de uso

???+ success "Redistribuição pelo tipo de uso"
    **Como** coordenação de Operações<br>
    **Quero** saber que tipos de uso existem e em que estações cada um esvazia ou enche as docas no pico<br>
    **Para** definir a rota e o horário dos caminhões<br>
    **Objetivo** reduzir em 15% as estações vazias ou cheias no pico (Canvas, seção 4)

    **Critérios de aceite:**

    - [x] As viagens são agrupadas em 3 a 8 tipos de uso, o menor com ao menos 3% das viagens → **8 tipos, o menor com 8,7%**
    - [x] Silhueta ≥ 0,25 → **0,277**
    - [x] Estabilidade: ARI ≥ 0,80 entre 5 reajustes → **0,965 (mínimo 0,955)**
    - [x] Uma viagem nova é classificada igual em ≥ 85% dos casos → **98,3%** (ajuste em 80%, teste nos 20% restantes)
    - [x] Cada tipo descrito por hora, dia, duração e distância → **8 de 8**
    - [x] Saldo por estação nas faixas de pico de dia útil, com o uso predominante → **1.831 estações de manhã e 1.848 à tarde**

    **Entrega:** `reports/tables/avaliacao/redistribuicao-manha-dia-util.csv`,
    `redistribuicao-tarde-dia-util.csv` e a aba *Redistribuição* da aplicação.

    !!! warning "Ressalva"
        É o **saldo de viagens**, não a ocupação das docas: mostra a pressão sobre cada
        estação, não quando ela de fato fica vazia. A meta de −15% só pode ser medida com o
        feed GBFS (pendência 1).

## 2. Casuais com perfil de membro

???+ success "Casuais com perfil de membro"
    **Como** Marketing<br>
    **Quero** saber quantos casuais já usam a bicicleta como os membros e onde eles estão<br>
    **Para** dirigir a campanha de assinatura a eles, e não a todos os casuais<br>
    **Objetivo** +5% de conversão na campanha dirigida, contra a campanha geral

    **Critérios de aceite:**

    - [x] O tipo de usuário distingue os tipos de uso (razão ≥ 1,3 entre a maior e a menor fatia de membros; p < 0,05) → **razão 1,51; p < 0,001; V de Cramér 0,20**
    - [x] A fatia de viagens de casuais em usos de membro é medida → **41,1% (274.871 de 669.319)**
    - [x] Lista das estações com mais casuais de perfil membro, marcando o entorno do Central Park → **1.823 estações**

    **Entrega:** `reports/tables/avaliacao/p3-estacoes-alvo-assinatura.csv` e a aba
    *Assinatura* da aplicação.

## 3. Uso predominante por estação

???+ success "Uso predominante por estação"
    **Como** Planejamento / Expansão<br>
    **Quero** ver no mapa o uso predominante de cada estação<br>
    **Para** decidir onde ampliar docas e onde abrir estações, pelo uso que cada área gera<br>
    **Objetivo** priorizar a expansão pelo uso, e não só pelo volume

    **Critérios de aceite:**

    - [x] Mapa das estações pelo uso predominante → **1.820 estações com ao menos 31 viagens**
    - [x] Perfil de uso por estação (fatia de cada tipo, de fim de semana e de membros) → **1.820 estações**

    **Entrega:** `reports/tables/avaliacao/perfil-de-uso-por-estacao.csv`,
    `docs/imagens/avaliacao/mapa-uso-por-estacao.png` e a aba *Expansão* da aplicação.

---

## Consolidado dos critérios de aceite

| Objetivo | Critérios de aceite | Concluídos | Observação |
|:---|:-:|:-:|:---|
| 1. Redistribuição pelo tipo de uso | 6 | 6 | 8 tipos; silhueta 0,277; ARI 0,965; 98,3% |
| 2. Casuais com perfil de membro | 3 | 3 | 41,1% das viagens de casuais em usos de membro |
| 3. Uso predominante por estação | 2 | 2 | 1.820 estações no mapa |
| **Total** | **11** | **11** | 12 critérios no notebook 05 (o 1º objetivo conta o número e o tamanho dos grupos em separado); ver [Avaliação](avaliacao.md) |

## Pendências de dados

Critérios em aberto que **não dependem de análise**, e sim de dado que não veio na origem.

| # | Pendência | Destrava | Responsável |
|:-:|:---|:---|:---|
| 1 | Ocupação das docas no tempo (feed GBFS `station_status`) | medir a meta de −15% de estações vazias ou cheias | Pablo Magalhães Holanda |
| 2 | Identificador anônimo de usuário | medir pessoas, e não viagens, na conversão de casuais | área de CRM do operador |
| 3 | Viagens que começam em Jersey City e Hoboken (arquivo `JC-…`) | incluir as estações de Nova Jersey | José Ricardo Teixera Lages Sampaio |
| 4 | Viagens de outros meses | confirmar os tipos de uso fora da primavera | Dalton Linconl Saraiva Damasceno Lima |

!!! info "Fonte"
    Critérios definidos a partir do [Canvas do Problema](pbl/canvas-do-problema.md), versão 1.1
    (seções 4 e 6), e do [Quadro PBL](pbl/quadro-pbl.md), encontros 1 e 2.
