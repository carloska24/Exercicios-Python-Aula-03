# Exercício 06 - Cadastro de três vendas
# Carlos Alexandre Duarte Pereira

vendas = []

for i in range(3):
    print(f"\nCadastro da venda {i + 1}")
    nome = input("Nome do produto: ")
    quantidade = int(input("Quantidade vendida: "))
    preco = float(input("Preço unitário: R$ "))

    venda = {
        "produto": nome,
        "quantidade": quantidade,
        "preco": preco
    }
    vendas.append(venda)

print("\nVendas cadastradas:")
for i in range(len(vendas)):
    venda = vendas[i]
    print(f"Venda {i + 1}: {venda['produto']} | "
          f"Quantidade: {venda['quantidade']} | "
          f"Preço unitário: R$ {venda['preco']:.2f}")
