# Canvas do Problema

> Preenchido no Encontro 1 e revisado a cada encontro. É o artefato de rastreabilidade
> entre o pedido de quem demanda o projeto e o que a equipe efetivamente fez.

**Equipe:** José Ricardo Teixera Lages Sampaio, Gustavo de Oliveira Rocha, Dalton Linconl
Saraiva Damasceno Lima, Pablo Magalhães Holanda · **Trilha:** Mobilidade urbana — tipos de uso
da bicicleta compartilhada (Citi Bike, NYC) · **Versão:** 1.1 · **Data:** 07/12/2026

---

## 1 · Contexto de negócio

A operadora do sistema de bicicletas compartilhadas de Nova York (Citi Bike) mantém cerca de
2 mil estações e dezenas de milhares de bicicletas, clássicas e elétricas. Quem decide: a
equipe de **Operações / Rebalanceamento** (para onde vão os caminhões que movem bicicletas
entre estações), o **Marketing / CRM** (ofertas de assinatura para usuários casuais) e o
**Planejamento / Expansão** (onde abrir ou ampliar estações).

## 2 · A dor

Hoje a operadora trata todas as viagens como iguais. Na prática há usos muito diferentes —
ida ao trabalho no pico, passeio de fim de semana, trajeto curto de última milha, viagem de
lazer de casual —, e cada um esvazia ou lota estações em horários diferentes. Sofrem o
usuário que encontra a estação vazia ou cheia, a equipe de rebalanceamento que manda
caminhões sem saber o padrão, e o Marketing, que oferece assinatura a todo casual por igual.

## 3 · Objetivo de negócio

Responder: **que tipos de uso da bicicleta existem, e onde e quando cada um acontece?** Com
isso a operadora decide (1) a rota e o horário dos caminhões de redistribuição por tipo de
uso e estação, (2) quais usuários casuais que já se comportam como membros recebem a oferta
de assinatura e (3) que tipo de região gera que tipo de uso, para priorizar estações novas.

## 4 · Critério de sucesso do negócio

| Métrica | Meta |
|:---|:---|
| Estações vazias ou cheias nos horários de pico | reduzir 15% em 3 meses após usar os tipos de uso no plano de rebalanceamento |
| Conversão de casuais em membros | +5% de conversão na campanha dirigida, em 2 meses, contra a campanha geral |
| Uso das estações novas | estações abertas pelo mapa de uso com viagens/dia acima da mediana em 6 meses |

## 5 · Meta de mineração

Agrupamento (não supervisionado) de **viagens** pelo comportamento: hora do dia, dia útil ou
não, duração e distância. O rótulo `member_casual` fica **fora** do modelo: ele é usado só
depois, para perfilar os grupos e achar casuais com comportamento de membro. Identificadores
(`ride_id`, nomes e códigos de estação) e coordenadas também ficam fora do agrupamento; as
estações e coordenadas servem para mapear **onde** cada tipo de uso acontece.

## 6 · Critério de sucesso técnico

| Critério | Valor | Peso |
|:---|:---|:---|
| Silhueta do agrupamento final | ≥ 0,25 | crítico |
| Número de tipos de uso | de 3 a 8 | crítico |
| Menor grupo (participação nas viagens) | ≥ 3% das viagens | crítico |
| Estabilidade (ARI entre reajustes em amostras independentes) | ≥ 0,80 | crítico |
| Viagem nova classificada no mesmo tipo de uso (parte deixada de fora) | ≥ 85% | crítico |
| `member_casual`, fora do modelo, distingue os tipos de uso | razão ≥ 1,3 e p < 0,05 | crítico |
| Comparação de técnicas | ao menos 3 algoritmos de famílias diferentes | desejável |

Um critério crítico reprovado barra a implantação.

## 7 · Entidade de análise

Uma **viagem** (`ride_id`): a saída de uma bicicleta de uma estação até a devolução. É a
unidade em que o tipo de uso aparece (hora, duração, trajeto). Não usamos o usuário porque a
base não traz identificador de pessoa, nem a estação como linha, porque uma mesma estação
recebe vários tipos de uso; a estação entra depois, somando as viagens de cada grupo.

## 8 · Fonte e volume dos dados

| Item | Valor |
|:---|:---|
| Origem | Citi Bike System Data (Lyft), arquivo público mensal de viagens |
| Acesso | zip anual de 2023 em s3.amazonaws.com/tripdata, com o mês de maio em 4 partes CSV |
| Volume | 3.453.144 linhas × 13 colunas, ~675 MB |
| Período | Maio de 2023 (mês inteiro: as 4 partes integradas) |
| Permissões | Citi Bike Data License Agreement: uso livre com citação da fonte |
| Dado pessoal | Não há identificação de pessoa. Origem/destino e horário juntos podem ser sensíveis; o resultado é publicado só agregado por estação e tipo de uso. |

## 9 · Perguntas orientadas a dados (SMART)

1. Quantos tipos de uso distintos aparecem nas viagens de maio de 2023, e qual a participação
   de cada um no total de viagens?
2. Em que horas e dias da semana, e em quais estações, cada tipo de uso se concentra (top 10
   estações de saída e chegada por grupo, e o saldo por estação no pico)?
3. Que percentual das viagens de usuários casuais cai em tipos de uso dominados por membros,
   e em quais estações esses casuais estão?

## 10 · Restrições e riscos

| Tipo | Descrição |
|:---|:---|
| **Orçamentária** | Frota de caminhões de rebalanceamento limitada: a saída precisa priorizar poucas estações por turno |
| **Legal** | Licença de dados da Citi Bike exige citação; sem dado pessoal identificável |
| **Ética** | Não usar os grupos para tratar regiões de forma desigual sem olhar renda e acesso; casual não é sinônimo de turista |
| **Temporal** | Só um mês (maio): o padrão de inverno e de férias pode ser outro |
| **Qualidade** | Estações ausentes em algumas viagens, durações de segundos e de semanas, coordenadas impossíveis; o arquivo mensal vem em 4 partes |
| **Metodológica** | `member_casual` não pode entrar no agrupamento (vazamento de rótulo); duração e distância têm caudas longas e precisam de log |

## 11 · Ação esperada com o resultado

Operações recebe, por tipo de uso, as estações e horários que mais esvaziam ou lotam, para
montar as rotas dos caminhões; Marketing recebe a lista de estações onde casuais têm
comportamento de membro, para a campanha de assinatura; Expansão recebe o mapa de que tipo
de uso cada estação gera.

---

## Revisões do Canvas

| Encontro | O que mudou | Motivo |
|:-:|:---|:---|
| 1 | Versão inicial | Definição da pergunta: tipos de uso, onde e quando |
| 2 | Base trocada de uma parte do arquivo para as 4 partes de maio; volume e período da seção 8 atualizados | A EDA mostrou que as partes são cortadas pela estação de destino: uma parte sozinha dá saldo por estação falso |
| 3 | Critério desejável de comparar ao menos 3 algoritmos de famílias diferentes | Checklist da disciplina (4.1 e 4.4): comparar várias técnicas |

Um Canvas que não muda entre encontros é sinal de que ninguém o consultou.
