# =============================================
# Etapa 2: limpeza dos dados
# =============================================
# Rodar a partir da raiz do projeto: python scripts/02_limpeza.py

import pandas as pd

df = pd.read_csv("dados/brutos/pedidos_acai_brutos.csv")
print(f"Linhas no arquivo bruto: {len(df)}")


# ---------------------------------------------
# Problema 1: nomes das colunas para snake_case
# ---------------------------------------------
# rename recebe um dicionário {"nome antigo": "nome novo"}
df = df.rename(columns={
    "ID Pedido": "id_pedido",
    "Data do Pedido": "data_pedido",
    "Cliente": "cliente",
    "Bairro": "bairro",
    "Cidade": "cidade",
    "Produto": "produto",
    "Tamanho": "tamanho",
    "Quantidade": "quantidade",
    "Valor Total": "valor_total",
    "Forma de Pagamento": "forma_pagamento",
    "Avaliação": "avaliacao",
})


# ---------------------------------------------
# Problema 2: linhas duplicadas
# ---------------------------------------------
# Decisão: remover, porque são o mesmo pedido exportado duas vezes (inflariam o faturamento)
antes = len(df)
df = df.drop_duplicates()
print(f"Duplicados removidos: {antes - len(df)}")


# ---------------------------------------------
# Problema 3: datas em dois formatos
# ---------------------------------------------
# Armadilha: pd.to_datetime(format="mixed", dayfirst=True) trocou dia e mês em parte
# das datas ISO (ex.: 2026-07-01 virou 7 de janeiro), espalhando os pedidos de jan a dez.
# Decisão: converter cada formato separadamente, informando o formato exato.
eh_brasileiro = df["data_pedido"].str.contains("/")    # True para "15/07/2026"

datas_iso = pd.to_datetime(df.loc[~eh_brasileiro, "data_pedido"], format="%Y-%m-%d")
datas_br = pd.to_datetime(df.loc[eh_brasileiro, "data_pedido"], format="%d/%m/%Y")
df["data_pedido"] = pd.concat([datas_iso, datas_br])

# Teste de sanidade: o período tem que ser de julho a setembro de 2026
print("\n--- Datas convertidas ---")
print(f"Data mais antiga: {df['data_pedido'].min()}")
print(f"Data mais recente: {df['data_pedido'].max()}")
print(df["data_pedido"].dt.month.value_counts().sort_index())

# ---------------------------------------------
# Problema 4: cidade escrita de vários jeitos
# ---------------------------------------------
# strip() tira os espaços do início e do fim; title() deixa a primeira letra de cada palavra maiúscula.
# Armadilha: o title() transforma "Lauro de Freitas" em "Lauro De Freitas" (com D maiúsculo),
# por isso corrigimos esse caso com replace.
df["cidade"] = df["cidade"].str.strip().str.title().replace("Lauro De Freitas", "Lauro de Freitas")
print("\n--- Cidades ---")
print(df["cidade"].value_counts())


# ---------------------------------------------
# Problema 5: produto com acentos, maiúsculas e espaços duplos
# ---------------------------------------------
# Passo 1: deixar tudo num formato "base": sem espaços nas pontas, sem espaços duplos e minúsculo.
# Passo 2: um dicionário traduz cada forma "base" para o nome oficial do cardápio.
produto_base = (
    df["produto"]
    .str.strip()
    .str.replace(r"\s+", " ", regex=True)   # \s+ = um ou mais espaços seguidos -> vira um espaço só
    .str.lower()
)
mapa_produtos = {
    "açaí tradicional": "Açaí Tradicional",
    "acai tradicional": "Açaí Tradicional",
    "açaí com banana": "Açaí com Banana",
    "acai com banana": "Açaí com Banana",
    "açaí premium": "Açaí Premium",
    "cupuaçu": "Cupuaçu",
    "milkshake de açaí": "Milkshake de Açaí",
}
df["produto"] = produto_base.map(mapa_produtos)
# Teste de sanidade: nenhum produto pode ter ficado sem tradução (seria NaN)
print(f"\nProdutos sem tradução: {df['produto'].isna().sum()}")
print(df["produto"].value_counts())


# ---------------------------------------------
# Problema 6: forma de pagamento com variações e vazios
# ---------------------------------------------
# Decisão: vazios viram "Não informado" (o pedido existiu; só não sabemos como foi pago)
mapa_pagamentos = {
    "pix": "Pix",
    "cartão de crédito": "Cartão de Crédito",
    "cartao credito": "Cartão de Crédito",
    "crédito": "Cartão de Crédito",
    "cartão de débito": "Cartão de Débito",
    "debito": "Cartão de Débito",
    "dinheiro": "Dinheiro",
}
df["forma_pagamento"] = (
    df["forma_pagamento"].str.strip().str.lower().map(mapa_pagamentos).fillna("Não informado")
)
print("\n--- Formas de pagamento ---")
print(df["forma_pagamento"].value_counts())


# ---------------------------------------------
# Problema 7: valor_total como texto ("R$ 19,90")
# ---------------------------------------------
# Tira o "R$", tira os espaços, troca a vírgula por ponto e converte para número decimal (float)
df["valor_total"] = (
    df["valor_total"]
    .str.replace("R$", "", regex=False)
    .str.strip()
    .str.replace(",", ".", regex=False)
    .astype(float)
)


# ---------------------------------------------
# Problema 8: quantidades vazias, zero ou negativas
# ---------------------------------------------
# Decisão: remover essas linhas. Um pedido sem quantidade válida não é uma venda confiável,
# e são poucos casos (6 linhas, menos de 2% da base).
antes = len(df)
df = df[df["quantidade"] > 0]           # NaN, 0 e -2 não passam nesse filtro
df["quantidade"] = df["quantidade"].astype(int)
print(f"\nLinhas removidas por quantidade inválida: {antes - len(df)}")


# ---------------------------------------------
# Problema 9: avaliações vazias ou fora da escala de 1 a 5
# ---------------------------------------------
# Decisão: notas inválidas viram vazio (NaN), mas o pedido é MANTIDO.
# O pedido aconteceu; só a nota que não é confiável. Médias de avaliação ignoram os vazios.
df.loc[~df["avaliacao"].between(1, 5), "avaliacao"] = pd.NA
df["avaliacao"] = df["avaliacao"].astype("Int64")    # Int64 (com I maiúsculo) aceita vazios


# ---------------------------------------------
# Problema 10: clientes vazios
# ---------------------------------------------
# Decisão: preencher com "Não informado" e manter o pedido (a venda aconteceu)
df["cliente"] = df["cliente"].fillna("Não informado")


# ---------------------------------------------
# Resultado final e salvamento
# ---------------------------------------------
print("\n=== Base limpa ===")
print(f"Linhas finais: {len(df)}")
df.info()
print("\n--- Vazios restantes ---")
print(df.isna().sum())

df.to_csv("dados/limpos/pedidos_acai_limpos.csv", index=False)
print("\nArquivo salvo em dados/limpos/pedidos_acai_limpos.csv")