# Mini-projeto 2: Limpeza e análise de dados — Açaí da Bahia (delivery)

## Contexto

A **Açaí da Bahia** é um delivery de açaí que atende Salvador e Lauro de Freitas. Os pedidos do 3º trimestre de 2026 (julho a setembro) foram exportados do sistema para uma planilha, mas os dados vieram **bagunçados**: cada atendente digitou de um jeito, o sistema mudou o formato das datas no meio do caminho e alguns pedidos foram exportados duas vezes.

O dono quer saber como foi o trimestre, mas antes alguém precisa **limpar** os dados. Esse alguém é você.

> Dados fictícios, gerados para fins de estudo.

## O arquivo bruto: `pedidos_acai_brutos.csv`

| Coluna | O que deveria ter |
|---|---|
| ID Pedido | número único do pedido |
| Data do Pedido | data do pedido (julho a setembro de 2026) |
| Cliente | nome do cliente |
| Bairro | bairro de entrega |
| Cidade | Salvador ou Lauro de Freitas |
| Produto | um dos 5 produtos do cardápio |
| Tamanho | 300ml, 500ml ou 700ml |
| Quantidade | número de copos (inteiro, maior que zero) |
| Valor Total | valor do pedido em reais |
| Forma de Pagamento | Pix, Cartão de Crédito, Cartão de Débito ou Dinheiro |
| Avaliação | nota do cliente, de 1 a 5 |

**Cardápio:** Açaí Tradicional, Açaí com Banana, Açaí Premium, Cupuaçu e Milkshake de Açaí.

---

## Etapa 1 — Diagnóstico (`scripts/01_diagnostico.py`)

Antes de limpar, descubra **todos os problemas**. Para cada coluna, anote o que está errado.

Ferramentas: `head()`, `info()`, `shape`, `isna().sum()`, `duplicated().sum()`, `value_counts()`, `describe()`.

## Etapa 2 — Limpeza (`scripts/02_limpeza.py`)

1. Renomear as colunas para o padrão `snake_case` (sem espaços, sem acentos, minúsculas).
2. Remover as linhas duplicadas.
3. Converter as datas para o tipo data. **Teste de sanidade:** depois de converter, todas as datas devem estar entre 01/07/2026 e 30/09/2026.
4. Padronizar os textos de `cidade`, `produto` e `forma_pagamento` (cada valor escrito de um único jeito).
5. Converter o `valor_total` de texto ("R$ 19,90") para número (19.90).
6. Tratar as quantidades inválidas (vazias, zero ou negativas).
7. Tratar as avaliações inválidas (fora de 1 a 5) e as vazias.
8. Tratar clientes e formas de pagamento vazios.
9. Salvar o resultado em `dados/limpos/pedidos_acai_limpos.csv`.

**Para cada decisão de limpeza, escreva um comentário explicando o PORQUÊ** (ex.: "removi as linhas com quantidade zero porque um pedido sem itens não é uma venda").

## Etapa 3 — Análise (`scripts/03_analise.py`)

Usando os dados **limpos**:

- A1. Quantos pedidos, qual o faturamento, o ticket médio e a mediana do trimestre?
- A2. Faturamento e número de pedidos por mês. O negócio cresceu?
- A3. Qual produto mais vende? E qual tem a **melhor e a pior avaliação média**?
- A4. Qual o tamanho mais pedido?
- A5. Faturamento por cidade e os 5 bairros que mais faturam.
- A6. Participação (%) de cada forma de pagamento.
- A7. Qual o dia da semana com mais pedidos? O fim de semana vende mais?
- Desafio: algum produto tem avaliação muito abaixo dos outros? O que você recomendaria ao dono?

## Etapa 4 — README

Contexto, problemas encontrados nos dados, decisões de limpeza (e por quê), principais achados e recomendações, e como reproduzir.
