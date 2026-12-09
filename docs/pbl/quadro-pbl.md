# Quadro PBL — os encontros

> Preenchido no início de cada encontro. É a evidência do raciocínio, não do resultado.
>
> **Regra do quadro:** uma hipótese só sai da coluna 2 quando houver evidência que a
> confirme (vira Fato) ou que a refute (vira nota de rodapé no relatório). Hipóteses
> derrubadas **não são apagadas**: são parte do resultado.

---

## Encontro 1 — Confronto com o problema (até 24/11)

| FATOS | HIPÓTESES | QUESTÕES DE APRENDIZAGEM | PLANO DE AÇÃO |
|:---|:---|:---|:---|
| O arquivo de maio de 2023 tem 4 partes; a parte 1 tem 1 milhão de viagens | A parte 1 é a primeira quinzena do mês[^1] | Como agrupar sem rótulo e saber se o agrupamento é bom? | Ingerir as partes e conferir hash e número de linhas (José Ricardo, Gustavo) |
| Cada viagem tem início, fim, estações, coordenadas, tipo de bicicleta e de usuário | Existem usos distintos: trabalho no pico e passeio no fim de semana | Como representar a hora para que 23h e 0h fiquem vizinhas? | Montar o dicionário e rodar a EDA (José Ricardo, Gustavo) |
| Operações, Marketing e Expansão tratam todas as viagens como iguais | Casuais que usam como membros são o melhor alvo da assinatura | O `member_casual` pode entrar no modelo? | Escrever o Canvas com metas numéricas (equipe) |

**Socialização.** A unidade de análise é a **viagem**: o uso é dela, e não da estação. O
`member_casual` fica fora do modelo — senão a pergunta do Marketing vira circular.

## Encontro 2 — Dados e preparação (25/11 a 01/12)

| FATOS | HIPÓTESES | QUESTÕES DE APRENDIZAGEM | PLANO DE AÇÃO |
|:---|:---|:---|:---|
| Na parte 1, 24 estações têm zero chegadas; as partes se sobrepõem no tempo | As partes são cortadas pela estação de destino (confirmada) | Como conferir que a integração não perdeu nem duplicou viagens? | Integrar as 4 partes no notebook 02, conferindo contra o manifesto |
| Dia útil: picos curtos às 8h e 17h; fim de semana: viagens longas à tarde | Hora, dia e duração juntos separam os usos (confirmada no mapa de calor) | Log ou não na duração e na distância? | 5 variáveis de uso no notebook 03, com o Memorial Day como dia não útil |
| No mês, o saldo de cada estação é 0,5% do movimento; no pico da manhã, 229 estações passam de 10 bicicletas por dia | O desequilíbrio está no pico, não no mês (confirmada) | Como somar o saldo por faixa horária? | Saldo por dia útil em 7–10h e 16–19h, no notebook 05 |
| Viagens de 50 dias e de 100 km/h | O IQR serve para limpar a duração[^2] | — | Limites de domínio: 1 min, 3 h, 40 km/h |

**Socialização.** O professor pediu **comparar técnicas de famílias diferentes**: o Canvas
passa à versão 1.1 com o critério desejável de ao menos 3 algoritmos.

## Encontro 3 — Modelagem e avaliação (02/12 a 05/12)

| FATOS | HIPÓTESES | QUESTÕES DE APRENDIZAGEM | PLANO DE AÇÃO |
|:---|:---|:---|:---|
| 40 configurações de 4 algoritmos; 37 admitidas; K-Means vence com *k* = 8 (silhueta 0,277) | A mistura de Gaussianas separa melhor grupos elípticos[^3] | Silhueta e cotovelo concordam? | Conferir pelo cotovelo no 04-1 (Dalton) |
| O cotovelo aponta *k* = 5, numa curva sem quebra | Com 5 grupos os trajetos curtos da manhã, tarde e noite se juntam (confirmada) | O que se perde com menos grupos? | Tabela *k* = 5 × *k* = 8 e ressalva na modelagem |
| ARI 0,965 entre reajustes; 98,3% nos 20% deixados de fora | Os tipos são estáveis (confirmada) | Quanto vale a resposta em dinheiro? | Impacto com premissas explícitas e sensibilidade (Dalton) |
| 41,1% das viagens de casuais caem em usos de membro | O Central Park infla a lista com turistas (confirmada: 4 primeiras) | — | Marcar o entorno do Central Park na lista |

**Socialização.** 12 de 12 critérios: decisão de **implantar** como apoio ao planejamento,
em janelas.

## Encontro 4 — Implantação (06/12 a 07/12)

| FATOS | HIPÓTESES | QUESTÕES DE APRENDIZAGEM | PLANO DE AÇÃO |
|:---|:---|:---|:---|
| A função de implantação reclassifica a base 100% igual ao modelo | 10% das viagens ficam na fronteira entre dois tipos | Como classificar um arquivo com linhas ruins sem derrubar o lote? | Classificação em lote com o motivo de cada linha inválida (Pablo) |
| PSI entre as quinzenas de maio = 0,002 | Os tipos de uso são estáveis dentro do mês (confirmada) | Como saber se os tipos continuam valendo no inverno? | Linha de base + PSI mensal e aplicação Streamlit (Pablo) |
| — | — | — | Relatório final, apresentação e retrospectiva (equipe) |

[^1]: Refutada no Encontro 2: as partes se sobrepõem no tempo e são cortadas pela estação de
    destino. Analisar só a parte 1 daria saldo falso por estação.
[^2]: Refutada no Encontro 2: o IQR cortaria ~6% das viagens, quase todas passeios reais — um
    dos usos procurados.
[^3]: Refutada no Encontro 3: a mistura de Gaussianas teve a pior silhueta (0,213) e um
    componente com 38% das viagens.
