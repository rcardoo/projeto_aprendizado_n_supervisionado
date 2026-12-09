# Relatório final

**Tipos de uso da Citi Bike — maio de 2023**

| Equipe | Matrícula | Papel |
|:---|:---|:---|
| José Ricardo Teixera Lages Sampaio | 2651200 | explorar e tratar os dados |
| Gustavo de Oliveira Rocha | 2650874 | explorar e tratar os dados |
| Dalton Linconl Saraiva Damasceno Lima | 2650529 | treinamento e avaliação |
| Pablo Magalhães Holanda | 2650484 | implementação |

Período: 24/11/2026 a 07/12/2026 · Metodologia: CRISP-DM · Apresentação:
`docs/apresentacoes/apresentacao-final.pdf`

## 1. Resumo executivo

A operadora do Citi Bike trata todas as viagens como iguais. Este projeto mostrou que há
**oito tipos de uso**, separados pela hora, pelo dia, pela duração e pela distância — e que
cada um acontece em lugares e horários próprios:

- **Operações:** as estações de escritório de Tribeca e Midtown East **enchem de manhã e
  esvaziam à tarde** — North Moore St & Greenwich St recebe 69 bicicletas a mais por manhã
  de dia útil e perde 118 à tarde. Repor as 20 estações que mais esvaziam em cada pico custa
  cerca de **US$ 200 mil por ano** e preserva até **US$ 1,0 milhão** em viagens.
- **Marketing:** **41,1% das viagens de casuais** já seguem o padrão dos membros (trajetos de
  dia útil). Com 5% de conversão, são **4.581 novos membros e US$ 939 mil por ano** em
  anuidades (de US$ 225 mil a US$ 2,8 milhões, conforme as premissas).
- **Expansão:** cada estação tem um uso predominante no mapa; as de mais lazer são as menos
  movimentadas, mas concentram o público que ainda não é membro.

**12 de 12 critérios de sucesso atendidos** (9 críticos). **Decisão: implantar** como apoio
ao planejamento, em janelas (sombra, piloto, escala).

## 2. Entendimento do negócio

Detalhado em [Entendimento de negócio](entendimento-negocio.md) e no
[Canvas](pbl/canvas-do-problema.md): metas de negócio de −15% de estações vazias ou cheias
no pico e +5% de conversão na campanha dirigida; cronograma de 24/11 a 07/12; riscos com
contingência; requisitos legais e éticos (dados públicos, sem dado pessoal; o uso do tipo de
usuário só para descrever os grupos, nunca para tratar pessoas de forma diferente).

## 3. Entendimento dos dados

3.453.144 viagens em 4 arquivos. O achado que mudou o projeto: **as partes não são
intervalos de tempo**, e sim cortadas pela estação de destino — uma parte sozinha dá um
saldo falso por estação. A EDA mostrou os usos antes do modelo: dois picos curtos no dia útil
e uma mancha de viagens longas na tarde do fim de semana. Ver
[Entendimento dos dados](entendimento-dados.md) e [Análise exploratória](analise-exploratoria.md).

## 4. Preparação

Integração das 4 partes e 7 regras de limpeza (99,61% das viagens mantidas), e 5 variáveis de
uso: dia não útil (com o Memorial Day), hora em seno e cosseno, log da duração e log da
distância. `member_casual` fica **fora** do modelo. Ver [Preparação](preparacao.md).

## 5. Modelagem

40 configurações de **4 algoritmos de 3 famílias** (K-Means, Mini Batch K-Means, Birch e
Mistura de Gaussianas), com a regra de escolha declarada antes de rodar. Venceu o **K-Means
com 8 grupos** (silhueta 0,277; Davies-Bouldin 1,15). O cotovelo aponta 5 grupos; a escolha
de 8 está justificada na [Modelagem](modelagem.md).

## 6. Avaliação

Silhueta 0,277, estabilidade ARI 0,965, viagem nova classificada igual em 98,3%, e o tipo de
usuário — fora do modelo — muda entre os tipos (de 91% a 60% de membros; p < 0,001). Impacto
operacional e financeiro com premissas explícitas e sensibilidade. Ver
[Avaliação](avaliacao.md).

## 7. Implantação

Aplicação Streamlit com uma aba por área, classificação de uma viagem e de um arquivo
inteiro (com o motivo de cada linha inválida), marcação das viagens de fronteira (10%) e
monitoramento mensal por PSI (0,002 entre as quinzenas de maio: estável). Ver
[Implementação](implementacao.md).

| Ação | Responsável | Prazo |
|:---|:---|:---|
| Aplicação e listas para Operações e Marketing | Pablo Magalhães Holanda | 14/12/2026 |
| Janela sombra | Pablo Magalhães Holanda | 14/12/2026 a 12/01/2027 |
| Piloto dirigido | Pablo Magalhães Holanda, com Operações e Marketing | 13/01/2027 a 13/03/2027 |
| Feed GBFS de ocupação | Pablo Magalhães Holanda | 12/01/2027 |
| Viagens de Jersey City | José Ricardo Teixera Lages Sampaio · Gustavo de Oliveira Rocha | 31/01/2027 |
| Mês de inverno e retreino | Dalton Linconl Saraiva Damasceno Lima | 28/02/2027 e 06/2027 |

## 8. Limitações

- **Saldo de viagens, não ocupação das docas** — a meta de −15% precisa do feed GBFS.
- **Viagens, não pessoas** — a conversão de casuais é estimada por premissa.
- **Um só mês** — inverno e férias podem ter outros usos; o PSI mensal detecta a mudança.
- **Estrutura moderada** (silhueta 0,28) — o uso é um contínuo, e os tipos são cortes úteis
  nele; as viagens de fronteira são marcadas para revisão.
- **Jersey City e Hoboken** — origens em outro arquivo, não incluído.

## 9. Lições aprendidas

1. **Conferir a base antes de acreditar no nome do arquivo.** "Parte 1" não era a primeira
   quinzena; o cruzamento de origens e destinos por estação deveria ser o primeiro passo.
2. **Declarar a regra antes de ver o resultado.** A regra de admissão e de escolha evitou
   escolher o algoritmo pelo gosto — e deixou a divergência com o cotovelo explícita.
3. **Comparar famílias diferentes.** O K-Means venceu, mas só a comparação mostra que a
   resposta não depende de um algoritmo.
4. **Manter o rótulo de negócio fora do modelo** é o que permite usá-lo como resposta.
5. **Pôr preço nas premissas.** O impacto em dólar, com a sensibilidade, é o que a diretoria
   discute; um número único sem premissa não se sustenta.

## 10. Retrospectiva da equipe

A preencher pela equipe na reunião de encerramento (checklist 6.3), após a apresentação:

| Pergunta | Respostas da equipe |
|:---|:---|
| O que funcionou bem? | |
| O que não funcionou? | |
| O que faremos diferente no próximo projeto? | |
