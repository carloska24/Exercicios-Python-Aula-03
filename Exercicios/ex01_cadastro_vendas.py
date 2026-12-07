# Aula 03 - Exercício 01: Cadastro de cinco vendas
# Aluno: Carlos Alexandre Duarte Pereira
# Disciplina: Python para Data Science | Prof. Me. Daniel Vieira
# Fonte: Aula 03 - Python para Data Science.pdf (página 54)

'''
Enunciado:
Solicitar o valor de cinco vendas, armazenar os valores em uma lista,
exibir todas as vendas cadastradas e a quantidade de vendas realizadas.
'''

# Resolução
vendas = []

for i in range(5):
    valor = float(input(f"Valor da venda {i + 1}: R$ "))
    vendas.append(valor)

print("Vendas cadastradas:", vendas)
print("Quantidade de vendas realizadas:", len(vendas))
