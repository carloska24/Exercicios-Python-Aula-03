# Exercício 01 - Cadastro de cinco vendas
# Carlos Alexandre Duarte Pereira

vendas = []

for i in range(5):
    valor = float(input(f"Valor da venda {i + 1}: R$ "))
    vendas.append(valor)

print("Vendas cadastradas:", vendas)
print("Quantidade de vendas realizadas:", len(vendas))
