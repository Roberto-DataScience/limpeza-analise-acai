# Limpeza e Análise de Dados — Açaí da Bahia

Limpeza e análise dos pedidos de um delivery de açaí em Salvador e Lauro de Freitas (3º trimestre de 2026), usando **Python e pandas**.

> Os dados são fictícios, gerados para fins de estudo.

## 🎯 Contexto

Os pedidos de julho a setembro foram exportados do sistema do delivery, mas vieram bagunçados: cada atendente digitou de um jeito, as datas mudaram de formato no meio do caminho e alguns pedidos foram exportados duas vezes. O objetivo foi **limpar os dados** e responder como foi o trimestre.

## 🔍 Problemas encontrados nos dados brutos (322 linhas)

1. Nomes das colunas fora do padrão (espaços, maiúsculas e acentos).
2. **12 linhas duplicadas**, que inflariam o faturamento.
3. **Datas em dois formatos** misturados (`2026-07-15` e `15/07/2026`), salvas como texto.
4. Cidades, produtos e formas de pagamento escritos de vários jeitos (ex.: `Salvador`, `salvador`, `SALVADOR`, `" Salvador"`).
5. Valor total como texto (`"R$ 19,90"`), impedindo cálculos.
6. Quantidades vazias, zero ou negativas.
7. Avaliações vazias ou fora da escala de 1 a 5.
8. Clientes e formas de pagamento vazios.

## 🧹 Decisões de limpeza

| Problema | Decisão | Por quê |
|---|---|---|
| Duplicados | Removidos | Eram o mesmo pedido exportado duas vezes |
| Datas | Cada formato convertido separadamente | A conversão automática trocava dia e mês em parte das datas (ex.: 1º de julho virava 7 de janeiro) |
| Textos | Padronizados com `strip`, `lower` e dicionários de tradução | Cada valor passou a ser escrito de um único jeito |
| Quantidade inválida | Linha removida (6 casos, menos de 2%) | Sem quantidade válida, a venda não é confiável |
| Avaliação inválida | Só a nota foi apagada; o pedido foi mantido | A venda aconteceu; só a nota não era confiável |
| Cliente ou pagamento vazio | Preenchido com "Não informado" | A venda aconteceu, e removê-la distorceria o faturamento |

**Resultado:** base limpa com **304 pedidos**, todas as colunas com o tipo correto.

⚠️ **Teste de sanidade que evitou um erro grave:** a primeira conversão de datas espalhou os pedidos de janeiro a dezembro, quando a base é só de julho a setembro. O erro foi detectado conferindo o período e corrigido antes da análise.

## 📊 Principais achados

1. **Visão geral:** 304 pedidos e R$ 10.648,00 de faturamento no trimestre. Ticket médio de R$ 35,03 e mediana de R$ 26,90.
2. **Queda em setembro:** agosto foi o melhor mês (117 pedidos), mas setembro caiu 25% nos pedidos e terminou o trimestre abaixo de julho. O ticket médio subiu cerca de 5% no período, mas não compensou a queda no número de pedidos.
3. **Cupuaçu com rejeição alta:** avaliação média de 2,77, contra cerca de 4 dos demais produtos. Cerca de 40% das notas são 1 ou 2, e houve apenas uma nota 5 em 43 avaliações.
4. **Fim de semana mais forte:** cerca de 14% mais pedidos por dia do que os dias úteis. O sábado é o dia mais forte, e a quinta-feira, o mais fraco.
5. **Tamanho preferido:** o copo de 500ml representa 52% dos pedidos.
6. **Pagamento:** o Pix é a forma mais usada (40%), seguido do cartão de crédito (34%).

## 💡 Recomendações

- **Investigar a queda de setembro** (concorrência, divulgação, aplicativo de entrega) antes que ela continue.
- **Investigar o Cupuaçu:** se for possível, melhorar a qualidade; se não, rever o preço ou retirá-lo do cardápio.
- **Promoções nos dias mais fracos** (como a quinta-feira) para equilibrar o movimento, ou promoções de fim de semana para manter o ritmo.

## 📁 Estrutura do projeto

- `dados/brutos/` — arquivo original, sem alterações
- `dados/limpos/` — base limpa, gerada pelo script de limpeza
- `scripts/01_diagnostico.py` — investigação dos problemas
- `scripts/02_limpeza.py` — limpeza, com cada decisão comentada
- `scripts/03_analise.py` — análise dos dados limpos
- `ROTEIRO.md` — enunciado do projeto

## ▶️ Como reproduzir

```
pip install -r requirements.txt
python scripts/01_diagnostico.py
python scripts/02_limpeza.py
python scripts/03_analise.py
```

## 🛠️ Ferramentas

Python · pandas · Git e GitHub · VS Code

## 👤 Autor

**Pedro Roberto Menezes da Silva**, estudante de Análise de Dados.
[GitHub](https://github.com/Roberto-DataScience)