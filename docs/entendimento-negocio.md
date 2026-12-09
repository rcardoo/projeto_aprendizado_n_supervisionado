# Entendimento de negócio
## Marcos negociais

### Cronograma

| Fase CRISP-DM | Período | Responsáveis | Entregas |
|:---|:---|:---|:---|
| Preparação do ambiente e entendimento do negócio | até 24/11/2026 | toda a equipe | Canvas do Problema, Quadro PBL, critérios de sucesso, ambiente (uv) e repositório |
| Entendimento dos dados (coleta, descrição, EDA e qualidade) | 25/11 a 27/11/2026 | José Ricardo Teixera Lages Sampaio · Gustavo de Oliveira Rocha | ingestão conferida, dicionário de dados, notebooks 00 e 01, 11 insights |
| Preparação dos dados | 30/11 a 01/12/2026 | José Ricardo Teixera Lages Sampaio · Gustavo de Oliveira Rocha | regras de limpeza e notebooks 02 e 03 |
| Modelagem | 02/12 a 03/12/2026 | Dalton Linconl Saraiva Damasceno Lima | notebooks 04-0 e 04-1: 4 algoritmos comparados, modelo escolhido |
| Avaliação | 04/12 a 05/12/2026 | Dalton Linconl Saraiva Damasceno Lima | notebook 05: critérios, respostas ao negócio, impacto financeiro, decisão |
| Implantação, relatório final e apresentação | 06/12 a 07/12/2026 | Pablo Magalhães Holanda (com toda a equipe no relatório e nos slides) | notebook 06, aplicação Streamlit, relatório final e apresentação |

A análise exploratória levou três dias (25 a 27/11); a partir de 30/11, cada fase levou cerca
de dois dias.

### Entregas por fase

???+ abstract "Fase 1: Preparação do ambiente"
    - [x] Criar repositório no GitHub ([rcardoo/projeto_aprendizado_n_supervisionado](https://github.com/rcardoo/projeto_aprendizado_n_supervisionado))
    - [x] Instalar ferramentas do projeto

???+ abstract "Fase 2: Entendimento de negócio"
    - [x] Elaborar projeto inicial
    - [x] Produzir relatório mineração dos dados

???+ abstract "Fase 3: Entendimento dos dados"
    - [x] Gerar conjunto de dados
    - [x] Produzir relatório qualidade dos dados
    - [x] Realizar descrição dos dados
    - [x] Realizar análise exploratória
    - [x] Produzir relatório do entendimento dos dados

???+ abstract "Fase 4: Preparação dos dados"
    - [x] Gerar script de limpeza dos dados
    - [x] Gerar conjunto de dados processado
    - [x] Produzir relatório preparação dos dados

???+ abstract "Fase 5: Modelagem"
    - [x] Gerar desenho do experimento da modelagem
    - [x] Gerar script da modelagem
    - [x] Produzir relatório com os resultados

???+ abstract "Fase 6: Avaliação"
    - [x] Produzir relatório da avaliação dos resultados
    - [x] Produzir relatório das próximas etapas

???+ abstract "Fase 7: Implementação"
    - [x] Gerar desenho da implementação
    - [x] Desenvolver script da implementação
    - [x] Produzir relatório de monitoramento e manutenção dos modelos
    - [x] Produzir relatório final contendo todas as fases anteriores

## Avaliar a situação
A avaliação da situação de um projeto de ciência de dados é crucial para garantir o sucesso do projeto e maximizar o retorno sobre o investimento. Aqui estão algumas razões pelas quais é importante avaliar a situação de um projeto de ciência de dados:

- Recursos
- Requisitos do projeto
- Riscos
- Análise custo-benefício

Em resumo, a avaliação da situação de um projeto de ciência de dados é uma etapa crítica no processo de tomada de decisão e pode ajudar a maximizar o sucesso e o retorno sobre o investimento. Por isso, é importante dedicar tempo e esforços adequados para avaliar a situação do projeto antes de iniciá-lo.

### Recursos
Os recursos de um projeto de ciência de dados incluem uma combinação de recursos humanos, tecnológicos e financeiros. Recursos humanos incluem equipes de especialistas em ciência de dados, tecnologia da informação e negócios, que trabalham juntos para garantir o sucesso do projeto. Recursos tecnológicos incluem softwares de análise de dados, armazenamento de dados, infraestrutura de computação em nuvem e ferramentas de visualização de dados. Recursos financeiros incluem orçamentos para compra de tecnologia, contratação de equipes e gastos operacionais. É importante alocar adequadamente estes recursos para garantir o sucesso do projeto e maximizar o retorno sobre o investimento.

#### Equipe técnica
Um time técnico é responsável por garantir a eficiência e a qualidade de projetos de tecnologia da informação. Composto por profissionais como analistas de negócios, analistas de requisitos, arquitetos de dados, engenheiros de dados, analistas de business intelligence e cientistas de dados, o time trabalha em conjunto para compreender as necessidades dos negócios, coletar e armazenar dados relevantes, e transformá-los em insights valiosos para a tomada de decisões. Eles são essenciais para garantir a eficiência e a eficácia dos projetos de tecnologia da informação e ajudam a garantir que as soluções sejam alinhadas às estratégias de negócios. Abaixo segue o time com os repectivos nomes e funções:

|Nome|Matrícula|Papel no projeto|
|:---|:--------|:---------------|
|José Ricardo Teixera Lages Sampaio|2651200|Exploração e tratamento dos dados (EDA, qualidade e limpeza)|
|Gustavo de Oliveira Rocha|2650874|Exploração e tratamento dos dados (EDA, qualidade e limpeza)|
|Dalton Linconl Saraiva Damasceno Lima|2650529|Treinamento e avaliação do modelo|
|Pablo Magalhães Holanda|2650484|Implementação (aplicação, monitoramento e entrega)|

#### Esecialistas de negócio
Especialistas de negócios são indivíduos altamente qualificados que têm um conhecimento profundo da indústria e das operações de negócios da área. Eles trabalham em colaboração com equipes de tecnologia de dados para identificar oportunidades de melhoria em processos e tomar decisões informadas com base em dados. Eles também ajudam a definir objetivos e métricas claras para o projeto de dados, garantindo que ele esteja alinhado à estratégia de negócios geral da área. A presença de especialistas de negócios é crucial em projetos de dados, pois eles ajudam a garantir que os resultados sejam valiosos e relevantes para a empresa. Abaixo segue o time de especialistas para esse projeto:

O projeto é acadêmico e usa dados abertos do Citi Bike: não há especialistas nomeados da
operadora. Cada área abaixo é um **destinatário** das respostas; a equipe faz o papel de
validar se os tipos de uso fazem sentido no dia a dia de cada uma.

|Área|O que decide com o projeto|Entrega que recebe|
|:---|:-------------------------|:-----------------|
|Operações / Rebalanceamento|Rota e horário dos caminhões|Saldo de bicicletas por estação no pico da manhã e da tarde, com o tipo de uso predominante|
|Marketing / CRM|Para quem oferecer a assinatura|Estações onde casuais já usam a bicicleta como membros|
|Planejamento / Expansão|Onde abrir estações e de que tamanho|Mapa do tipo de uso predominante por estação|

#### Equipe de infraestrutura
A equipe de infraestrutura é responsável por fornecer a base tecnológica necessária para o sucesso de um projeto de ciência de dados. Eles gerenciam os recursos de computação, armazenamento e rede para suportar a coleta, processamento e análise de grandes quantidades de dados. Além disso, eles também fornecem segurança e backup dos dados, garantindo que eles estejam protegidos contra possíveis falhas ou ameaças. A equipe de infraestrutura é uma parte crucial do projeto de ciência de dados, pois sem uma infraestrutura robusta e confiável, a equipe de ciência de dados não poderá realizar suas tarefas e entregar resultados significativos.

Não há equipe de infraestrutura separada: o projeto roda nas máquinas da equipe, e a
implementação cuida do ambiente e da publicação.

|Recurso|Responsável|Detalhe|
|:------|:----------|:------|
|Ambiente Python (uv, Python 3.12) e aplicação Streamlit|Pablo Magalhães Holanda|roda localmente; `uv sync` recria o ambiente|
|Repositório e versões (git)|Pablo Magalhães Holanda|repositório local; as bases brutas ficam fora do versionamento e são baixadas por `invoke ingestao`|
|Computação|toda a equipe|computador pessoal: os 3,4 milhões de viagens cabem em ~1 GB de memória; a modelagem roda em minutos, sem nuvem|

#### Recursos financeiros
O projeto usa só dados públicos e ferramentas abertas (Python e bibliotecas livres) numa
máquina local. O custo é o tempo da equipe; não há licença nem infraestrutura paga. O custo
de **aplicar** os resultados (horas de caminhão, campanha de assinatura) é estimado, com
premissas explícitas, na [Avaliação](avaliacao.md#impacto-operacional-e-financeiro).

### Requisitos do projeto
A análise de requisitos é uma etapa iterativa e pode exigir várias revisões para garantir que todos os requisitos sejam cobertos e validados pelos stakeholders. Além disso, é importante manter uma comunicação clara e frequente com todas as partes interessadas para garantir que todos os requisitos sejam identificados e considerados no projeto.

#### Necessidades de negócio
Saber **que tipos de uso da bicicleta existem, e onde e quando cada um acontece**, para (1)
rotear os caminhões de redistribuição, (2) oferecer assinatura aos casuais que já usam a
bicicleta como membros e (3) escolher onde abrir estações. O detalhamento, em histórias de
usuário, está em [Critérios de sucesso](criterios-sucesso.md).

#### Requisitos funcionais
- classificar cada viagem num tipo de uso, e reclassificar viagens novas (uma a uma ou um
  arquivo inteiro) com o mesmo modelo;
- entregar, por tipo de uso, as estações e os horários de maior saída e chegada;
- entregar o saldo de bicicletas por estação no pico da manhã e da tarde de dia útil;
- entregar a lista de estações onde casuais têm comportamento de membro e o mapa do uso
  predominante por estação;
- reprocessar tudo a cada mês novo sem passo manual (`uv run invoke ingestao` e
  `uv run invoke notebooks`).

#### Requisitos técnicos
No que tange ao campo ciência de dados dentro de projetos que envolvem essa área, almeja-se extrair insights significativos sobre os dados do projeto, para os interessados das áreas de negócio, utilizando-se uma abordagem multidisciplinar que combina princípios e práticas das áreas de matemática, estatística, inteligência artificial e engenharia da computação.

|Ferramenta            | Descrição                            |
|:---------------------|:--------------------------------     |
|:simple-github: Git|Controle de versões (repositório local; remoto a criar).|
|:simple-uv: uv|Para gerenciamento de libs do projeto.|
|:simple-python: uv python|Controle de versões do python.        |
|:simple-jupyter:Jupyter notebook|Ambiente para escrever os scripts necessários.|
|:fontawesome-solid-list-check: Python|Realizar as atividades de ETL, análise exploratória dos dados e construção de modelos, bem como atividades relacionadas.|
|:material-bookshelf: Bibliotecas|pandas, numpy, pyarrow, scipy, scikit-learn, matplotlib, seaborn, streamlit, mkdocs-material.|

#### Requisitos de dados
O arquivo mensal de viagens do Citi Bike (maio de 2023, quatro partes em CSV), com início e
fim da viagem, estação, latitude e longitude de origem e de destino, tipo de bicicleta e tipo
de usuário. A carga é conferida por SHA-256 e número de linhas (`src/data/ingestao.py`) e o
dicionário está em `references/dicionario-de-dados.md`. Para a redistribuição ficar
completa falta a **capacidade e a ocupação das docas** (feed GBFS `station_status`), que não
vem no arquivo de viagens — registrada como pendência de dados.

#### Requisitos legais e éticos
- **Licença:** os dados são publicados pela Lyft/Citi Bike sob o *Citi Bike Data License
  Agreement*, que permite o uso com citação da fonte — feita em [Fonte dos dados](fonte-dados.md).
- **Dado pessoal:** a base não identifica pessoas (não há nome, cartão ou identificador de
  usuário). Origem, destino e horário juntos poderiam, em tese, apontar a rotina de alguém;
  por isso nenhum resultado é publicado no nível da viagem — só agregado por estação e por
  tipo de uso.
- **Uso justo:** os tipos de uso não devem servir para tratar bairros de forma desigual sem
  olhar renda e acesso (ex.: tirar caminhões das áreas de menor movimento). "Casual" não é
  sinônimo de "turista", e a campanha de assinatura não deve excluir ninguém pelo bairro.

### Riscos
Os projetos de ciência de dados apresentam alguns riscos que devem ser considerados e gerenciados para garantir o sucesso do projeto. Alguns dos riscos mais comuns incluem:

- Qualidade dos dados: A qualidade dos dados é uma preocupação crítica na ciência de dados, pois dados ruins podem levar a resultados errados ou imprecisos.
- Complexidade do projeto: Projetos de ciência de dados podem ser complexos e exigir recursos avançados, o que pode levar a problemas de escalabilidade e desafios técnicos.
- Segurança dos dados: É importante proteger os dados sensíveis e garantir a privacidade dos indivíduos, o que pode ser desafiador em projetos de ciência de dados.
- Falha de adesão ao projeto: O fracasso na adesão ao projeto pode resultar em baixa qualidade dos dados, atrasos no cronograma e custos excessivos.
- Inconsistência de dados: Diferentes fontes de dados podem fornecer informações inconsistentes, o que pode levar a resultados imprecisos ou equivocados.

É importante identificar e gerenciar estes riscos com antecedência para garantir o sucesso do projeto de ciência de dados.

Riscos deste projeto e plano de contingência:

| Risco | Probabilidade | Contingência | O que aconteceu |
|:---|:-:|:---|:---|
| A base não representar o mês inteiro | média | conferir volume, período e estações de cada arquivo antes de analisar | **ocorreu:** as 4 partes são cortadas pela estação de destino; resolvido integrando as 4 (uma parte sozinha daria saldo por estação falso) |
| Coordenadas e durações com erro (GPS das elétricas, bicicletas não devolvidas) | alta | regras de limpeza com motivo e contagem (notebook 02) | 0,39% das viagens removidas |
| Vazamento de rótulo: o tipo de usuário entrar no modelo | média | `member_casual` reservado, usado só para descrever | os tipos de uso foram definidos só pelo comportamento |
| Os grupos não serem estáveis (mudarem a cada ajuste) | média | critério crítico de estabilidade (ARI ≥ 0,80) e comparação de 4 algoritmos | ver [Avaliação](avaliacao.md) |
| Saldo de viagens não ser ocupação de docas | alta | declarar a ressalva; pedir o feed GBFS como próxima etapa | pendência de dados registrada |
| Casual contado como "potencial assinante" ser turista | alta | excluir o entorno do Central Park da lista-alvo; medir viagens, não pessoas | ressalva na lista de estações-alvo |
| Um mês (maio) não representar o ano | alta | monitoramento mensal com PSI e retreino por gatilho | declarado como limitação |
| Atraso de uma fase do cronograma | média | fases curtas (2 dias) com entregas próprias; a modelagem roda em minutos | cronograma cumprido |

### Plano do projeto

| Fase CRISP-DM | Entregas | Notebook / página | Encontro |
|:---|:---|:---|:-:|
| 1. Entendimento do negócio | Canvas, Quadro PBL, critérios de sucesso, esta página | `docs/pbl/`, `docs/criterios-sucesso.md` | 1 |
| 2. Entendimento dos dados | ingestão conferida, dicionário, EDA em 8 etapas, qualidade | `src/data/ingestao.py`, `00`, `01` | 2 |
| 3. Preparação dos dados | integração, limpeza, variáveis de uso | `02`, `03` | 2 |
| 4. Modelagem | 40 configurações de 4 algoritmos, cotovelo, escolha | `04-0`, `04-1` | 3 |
| 5. Avaliação | critérios, respostas ao negócio, impacto, revisão, decisão | `05` | 3 |
| 6. Implantação | artefato, aplicação, lote, monitoramento, relatório final | `06`, `src/deployment/app.py`, `docs/relatorio-final.md` | 4 |

### Análise custo-benefício
O custo de produzir e manter o modelo é baixo: dados públicos, ferramentas livres, um
computador e reprocessamento mensal automatizado. O benefício tem dois lados, estimados com
premissas explícitas na [Avaliação](avaliacao.md#impacto-operacional-e-financeiro):

- **operacional:** caminhões mandados às estações que esvaziam e acumulam no pico, no
  horário certo, em vez de rotas fixas;
- **financeiro:** uma campanha de assinatura dirigida aos casuais que já usam a bicicleta
  como membros, em vez de oferecer a todo casual por igual.

## Mineração de dados
A meta de mineração é um **agrupamento** (aprendizado não supervisionado) das **viagens** pelo
comportamento: hora do dia (seno e cosseno), dia útil ou não, duração e distância (em log). O
rótulo `member_casual` fica **fora** do modelo e é usado depois para perfilar os grupos e achar
casuais com comportamento de membro; estações e coordenadas ficam fora e servem para mapear
**onde** cada uso acontece. Quatro algoritmos de três famílias (K-Means e Mini Batch K-Means,
Birch, mistura de Gaussianas) são comparados na mesma régua (silhueta), com uma regra de
admissão declarada antes do resultado (4 a 8 grupos, o menor com ao menos 3% das viagens,
nenhum com mais de 60%). Os dados brutos ficam em `data/raw` (imutáveis); a base curada e a
preparada, em `data/processed`.

Após as transformações, os dados são armazenados no Data Warehouse corporativo para que outros profissionais envolvidos no projeto possam consumir os dados e atuar nas respectivas especialidades:

- Business intelligence
- Analytics
- Ciência de dados
- Governança dos dados

Todo processo da coleta de dados é influenciado por questões éticas, como a privacidade e a segurança dos dados. A área de governança de dados tem o foco em garantir que sejam cumpridas as leis e regulamentos aplicáveis, incluindo a proteção de dados pessoais, e que os dados coletados sejam usados ​​de maneira responsável e respeitosa.

Em resumo, essa é uma etapa crítica no processo de mineração de dados e requer planejamento cuidadoso e atenção aos detalhes para garantir resultados precisos e confiáveis. Os especialistas do negócio devem selecionar cuidadosamente as fontes de dados e garantir que as práticas de coleta de dados sejam éticas e adequadas às leis e regulamentos aplicáveis.
