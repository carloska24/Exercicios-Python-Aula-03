# Aula 03 - Exercício 02: Indicadores das vendas
# Aluno: Carlos Alexandre Duarte Pereira
# Disciplina: Python para Data Science | Prof. Me. Daniel Vieira
# Fonte: Aula 03 - Python para Data Science.pdf (página 55)

'''
Enunciado:
Utilizar a lista de vendas da atividade anterior para calcular o valor
total, a média, a maior venda e a menor venda.
Exemplo de dados: vendas = [150, 350, 280, 500, 720].
'''

# Resolução
# Repito o cadastro para este arquivo funcionar sozinho.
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
