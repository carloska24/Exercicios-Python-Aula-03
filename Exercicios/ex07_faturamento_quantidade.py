# Aula 03 - Exercício 07: Faturamento e quantidade de produtos
# Aluno: Carlos Alexandre Duarte Pereira
# Disciplina: Python para Data Science | Prof. Me. Daniel Vieira
# Fonte: Aula 03 - Python para Data Science.pdf (página 61)

'''
Enunciado:
Usar a lista de dicionários da atividade anterior para exibir o valor
total de cada venda, o faturamento total e a quantidade de produtos vendidos.
'''

# Resolução
# Repito o cadastro do exercício 6 para executar este arquivo sozinho.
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
