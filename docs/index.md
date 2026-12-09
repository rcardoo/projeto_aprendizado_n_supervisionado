# Tipos de uso da Citi Bike — maio de 2023

## Introdução

O Citi Bike, sistema de bicicletas compartilhadas de Nova York, tem cerca de 1.850 estações
em Manhattan, Brooklyn, Queens e Bronx. A operadora trata todas as viagens como iguais — mas
a ida ao trabalho às 8h, o trajeto curto de última milha e o passeio de sábado à tarde pedem
decisões diferentes: **Operações** manda caminhões sem saber que uso esvazia cada estação,
**Marketing** oferece a assinatura a todo casual por igual e **Expansão** não sabe que uso
cada área gera.

Este projeto responde: **que tipos de uso da bicicleta existem, e onde e quando cada um
acontece?** — agrupando as 3,44 milhões de viagens de maio de 2023 pela hora, pelo dia, pela
duração e pela distância.

**Resultado em uma frase:** oito tipos de uso; as estações de escritório **enchem de manhã e
esvaziam à tarde** (até 118 bicicletas por dia útil), e **41% das viagens de casuais** já
seguem o padrão dos membros — um público estimado em 4,6 mil novos assinantes, ou US$ 0,9
milhão por ano.

![Quando cada tipo de uso acontece](imagens/modelagem/uso-por-hora.png)

## Dados do projeto

Viagens de **maio de 2023** do [Citi Bike System Data](https://citibikenyc.com/system-data):
3.453.144 viagens em quatro arquivos CSV (~675 MB), com estação, coordenadas, horário, tipo
de bicicleta e tipo de usuário. A base é pública e não traz dado pessoal. Detalhes em
[Fonte dos dados](fonte-dados.md) e [Entendimento dos dados](entendimento-dados.md).

### Levantamento inicial

!!! info "Tipo do projeto"
    - [x] Análise exploratória
    - [ ] Modelo preditivo
    - [x] Modelo de classificação
    - [x] Modelo de agrupamento
    - [ ] Detecção de anomalias

### Nível de acesso

!!! warning "Confidencialidade"
    - [x] Público
    - [ ] Interno (toda a organização)
    - [ ] Restrito (apenas a área requisitante)

### Objetivos de negócio

!!! quote ""
    1. **Operações:** planejar a redistribuição pelo tipo de uso que esvazia ou enche cada
       estação no pico.
    2. **Marketing:** achar os casuais que já usam a bicicleta como membros, para a campanha
       de assinatura.
    3. **Expansão:** conhecer o uso predominante de cada estação.

    O detalhamento está em [Critérios de sucesso](criterios-sucesso.md) e no
    [Canvas do Problema](pbl/canvas-do-problema.md).

## Sobre o projeto

### Histórico do documento

| Data       | Versão | Descrição                                                         | Autor |
| :--------- | :----- | :---------------------------------------------------------------- | :---- |
| 24/11/2026 | 1.0    | Canvas, critérios, equipe, cronograma e riscos                    | equipe |
| 27/11/2026 | 1.1    | Base trocada para as 4 partes do mês (achado da EDA); critério de comparar técnicas | José Ricardo, Gustavo |
| 03/12/2026 | 1.2    | Modelagem: 40 configurações de 4 algoritmos                       | Dalton |
| 05/12/2026 | 1.3    | Avaliação, impacto operacional e financeiro                       | Dalton |
| 07/12/2026 | 2.0    | Implantação, relatório final e apresentação                       | Pablo |

### Dados do solicitante

``` mermaid
flowchart TD
    id1[Operadora do sistema de bicicletas] --o id2[Operações / redistribuição]
    id1 --o id3[Marketing / CRM]
    id1 --o id4[Planejamento / Expansão]
```

| Nome | Cargo / Função | E-mail |
| :--- | :--- | :--- |
| Coordenação de Operações | Define a rota e o horário dos caminhões de redistribuição | — |
| Marketing / CRM | Define o público da campanha de assinatura | — |
| Planejamento / Expansão | Decide onde ampliar docas e abrir estações | — |

Os solicitantes são papéis, e não pessoas: o projeto usa dados abertos, sem cliente interno.

### Dados da equipe técnica

| Nome | Matrícula | Papel no projeto |
| :--- | :--- | :--- |
| José Ricardo Teixera Lages Sampaio | 2651200 | explorar e tratar os dados |
| Gustavo de Oliveira Rocha | 2650874 | explorar e tratar os dados |
| Dalton Linconl Saraiva Damasceno Lima | 2650529 | treinamento e avaliação |
| Pablo Magalhães Holanda | 2650484 | implementação |
