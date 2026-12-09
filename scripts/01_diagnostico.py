# =============================================
# Etapa 1: diagnóstico dos dados brutos
# =============================================
# Objetivo: encontrar TODOS os problemas antes de limpar.
# Rodar a partir da raiz do projeto: python scripts/01_diagnostico.py

import pandas as pd

df = pd.read_csv("dados/brutos/pedidos_acai_brutos.csv")

print("\n=== Formato (linhas, colunas) ===")
print(df.shape)

print("\n=== Informações das colunas (tipos e não nulos) ===")
df.info()

print("\n=== 10 primeiras linhas ===")
print(df.head(10))

print("\n=== Valores vazios por coluna ===")
print(df.isna().sum())

print("\n=== Linhas duplicadas ===")
print(df.duplicated().sum())

print("\n=== Nomes das colunas ===")
print(list(df.columns))

# Como cada coluna de texto está escrita (dropna=False mostra também os vazios)
for coluna in ["Cidade", "Produto", "Tamanho", "Forma de Pagamento"]:
    print(f"\n=== {coluna} ===")
    print(df[coluna].value_counts(dropna=False))

for coluna in ["Quantidade", "Avaliação"]:
    print(f"\n=== {coluna} ===")
    print(df[coluna].value_counts(dropna=False).sort_index())

print("\n=== Amostra de datas ===")
print(df["Data do Pedido"].sample(10, random_state=1))

print("\n=== Amostra de valores ===")
print(df["Valor Total"].head(10))


# =============================================
# PROBLEMAS ENCONTRADOS (322 linhas brutas)
# =============================================
# 1. Nomes das colunas: fora do padrão snake_case (espaços, maiúsculas e acento).
# 2. Linhas duplicadas: 12 pedidos exportados duas vezes (inflariam o faturamento).
# 3. Data do Pedido: dois formatos misturados (2026-07-15 e 15/07/2026) e tipo texto (str).
# 4. Cidade: o mesmo valor escrito de vários jeitos (maiúsculas, minúsculas e espaços
#    extras no início ou no fim). Ex.: Salvador, salvador, SALVADOR, " Salvador".
# 5. Produto: variações de acento, maiúsculas e espaços duplos.
#    Ex.: Açaí Tradicional, acai tradicional, "Açaí  Tradicional", AÇAÍ TRADICIONAL.
# 6. Forma de Pagamento: variações de escrita (Pix, PIX, pix; Cartão de Crédito,
#    cartao credito, Crédito...) e 4 valores vazios.
# 7. Valor Total: texto no formato "R$ 19,90" (com R$ e vírgula decimal); não permite contas.
# 8. Quantidade: 4 vazios, um valor 0 e um valor negativo (-2), que não fazem sentido.
# 9. Avaliação: 9 vazios e 2 notas fora da escala de 1 a 5 (um 10 e um 0).
# 10. Cliente: 7 valores vazios.