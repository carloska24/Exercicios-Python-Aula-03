# Exercício 03 - Meta de vendas
# Carlos Alexandre Duarte Pereira

vendas = []
for i in range(5):
    valor = float(input(f"Valor da venda {i + 1}: R$ "))
    vendas.append(valor)

meta = 500
atingiram_meta = 0

for valor in vendas:
    # Uma venda de exatamente R$ 500,00 também atinge a meta.
    if valor >= meta:
        print(f"Venda que atingiu a meta: R$ {valor:.2f}")
        atingiram_meta += 1
    else:
        print(f"Venda que não atingiu a meta: R$ {valor:.2f}")

percentual = atingiram_meta / len(vendas) * 100
print("Quantidade de vendas que atingiram a meta:", atingiram_meta)
print(f"Percentual de vendas que atingiram a meta: {percentual:.2f}%")
