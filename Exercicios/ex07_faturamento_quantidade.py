# Exercício 07 - Faturamento e quantidade
# Carlos Alexandre Duarte Pereira

vendas = []
for i in range(3):
    print(f"\nCadastro da venda {i + 1}")
    nome = input("Nome do produto: ")
    quantidade = int(input("Quantidade vendida: "))
    preco = float(input("Preço unitário: R$ "))
    venda = {"produto": nome, "quantidade": quantidade, "preco": preco}
    vendas.append(venda)

faturamento = 0
quantidade_total = 0

print("\nValor total de cada venda:")
for venda in vendas:
    total_venda = venda["quantidade"] * venda["preco"]
    faturamento += total_venda
    quantidade_total += venda["quantidade"]
    print(f"{venda['produto']}: R$ {total_venda:.2f}")

print(f"Faturamento total: R$ {faturamento:.2f}")
print("Quantidade total de produtos vendidos:", quantidade_total)
