# =============================================
# Etapa 3: análise dos dados limpos
# =============================================
# Rodar a partir da raiz do projeto: python scripts/03_analise.py

import pandas as pd

# parse_dates: o CSV guarda datas como texto; isso as converte para data de novo na leitura
df = pd.read_csv("dados/limpos/pedidos_acai_limpos.csv", parse_dates=["data_pedido"])


# A1. Pedidos, faturamento, ticket médio e mediana do trimestre
print("\n=== A1: visão geral ===")
print(f"Pedidos: {len(df)}")
print(f"Faturamento: R$ {df['valor_total'].sum():.2f}")
print(f"Ticket médio: R$ {df['valor_total'].mean():.2f}")
print(f"Mediana: R$ {df['valor_total'].median():.2f}")


# A2. Faturamento e pedidos por mês
# .dt.month extrai o mês de uma coluna de datas (só funciona porque a coluna é datetime!)
print("\n=== A2: por mês ===")
df["mes"] = df["data_pedido"].dt.month
por_mes = df.groupby("mes").agg(
    pedidos=("id_pedido", "count"),
    faturamento=("valor_total", "sum"),
    ticket_medio=("valor_total", "mean"),
).round(2)
print(por_mes)


# A3. Produtos: vendas e avaliação média
# mean() ignora as avaliações vazias automaticamente
print("\n=== A3: produtos ===")
por_produto = df.groupby("produto").agg(
    pedidos=("id_pedido", "count"),
    faturamento=("valor_total", "sum"),
    avaliacao_media=("avaliacao", "mean"),
).round(2).sort_values("faturamento", ascending=False)
print(por_produto)


# A4. Tamanho mais pedido (com percentual)
print("\n=== A4: tamanhos ===")
print((df["tamanho"].value_counts(normalize=True) * 100).round(2))


# A5. Faturamento por cidade e top 5 bairros
print("\n=== A5: cidades ===")
print(df.groupby("cidade").agg(
    pedidos=("id_pedido", "count"),
    faturamento=("valor_total", "sum"),
    ticket_medio=("valor_total", "mean"),
).round(2))
print("\n--- Top 5 bairros ---")
print(df.groupby("bairro")["valor_total"].sum().sort_values(ascending=False).head(5).round(2))


# A6. Participação de cada forma de pagamento
print("\n=== A6: formas de pagamento (%) ===")
print((df["forma_pagamento"].value_counts(normalize=True) * 100).round(2))


# A7. Dia da semana
# .dt.dayofweek devolve 0 = segunda ... 6 = domingo
print("\n=== A7: dias da semana ===")
nomes_dias = {0: "Segunda", 1: "Terça", 2: "Quarta", 3: "Quinta", 4: "Sexta", 5: "Sábado", 6: "Domingo"}
df["dia_semana"] = df["data_pedido"].dt.dayofweek.map(nomes_dias)
ordem = list(nomes_dias.values())
por_dia = df.groupby("dia_semana").agg(
    pedidos=("id_pedido", "count"),
    faturamento=("valor_total", "sum"),
).reindex(ordem).round(2)
print(por_dia)
df["fim_de_semana"] = df["data_pedido"].dt.dayofweek >= 5
print("\n--- Média de pedidos por dia: fim de semana x dias úteis ---")
dias_distintos = df.groupby("fim_de_semana")["data_pedido"].nunique()
pedidos_tipo = df.groupby("fim_de_semana")["id_pedido"].count()
print((pedidos_tipo / dias_distintos).round(2).rename({False: "Dia útil", True: "Fim de semana"}))


# Desafio: avaliações do Cupuaçu x demais produtos
print("\n=== Desafio: distribuição das notas do Cupuaçu ===")
print(df[df["produto"] == "Cupuaçu"]["avaliacao"].value_counts().sort_index())
