# Aula 03 - Exercício 06: Lista de dicionários de vendas
# Aluno: Carlos Alexandre Duarte Pereira
# Disciplina: Python para Data Science | Prof. Me. Daniel Vieira
# Fonte: Aula 03 - Python para Data Science.pdf (página 60)

'''
Enunciado:
Cadastrar três vendas com nome do produto, quantidade vendida e preço
unitário. Cada venda deve ser um dicionário dentro de uma lista.
Ao final, exibir todas as vendas cadastradas.
'''

# Resolução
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
