# Exercício 02 - Indicadores das vendas
# Carlos Alexandre Duarte Pereira

vendas = []
for i in range(5):
    valor = float(input(f"Valor da venda {i + 1}: R$ "))
    vendas.append(valor)

total = sum(vendas)
media = total / len(vendas)
maior = max(vendas)
menor = min(vendas)

print(f"Valor total das vendas: R$ {total:.2f}")
print(f"Valor médio das vendas: R$ {media:.2f}")
print(f"Maior venda: R$ {maior:.2f}")
print(f"Menor venda: R$ {menor:.2f}")
