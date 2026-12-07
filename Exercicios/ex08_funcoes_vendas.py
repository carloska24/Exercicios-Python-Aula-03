# Aula 03 - Exercício 08: Funções para analisar as vendas
# Aluno: Carlos Alexandre Duarte Pereira
# Disciplina: Python para Data Science | Prof. Me. Daniel Vieira
# Fonte: Aula 03 - Python para Data Science.pdf (página 62)

'''
Enunciado:
Criar as funções calcular_faturamento(vendas), calcular_quantidade(vendas)
e calcular_ticket_medio(vendas). Cada função deve receber a lista de vendas
e devolver o resultado com return. O ticket médio é o valor por registro.
'''

# Resolução
def calcular_faturamento(vendas):
    total = 0
    for venda in vendas:
        total += venda["quantidade"] * venda["preco"]
    return total


def calcular_quantidade(vendas):
    quantidade = 0
    for venda in vendas:
        quantidade += venda["quantidade"]
    return quantidade


def calcular_ticket_medio(vendas):
    if len(vendas) == 0:
        return 0
    return calcular_faturamento(vendas) / len(vendas)


vendas = []
for i in range(3):
    print(f"\nCadastro da venda {i + 1}")
    nome = input("Nome do produto: ")
    quantidade = int(input("Quantidade vendida: "))
    preco = float(input("Preço unitário: R$ "))
    venda = {"produto": nome, "quantidade": quantidade, "preco": preco}
    vendas.append(venda)

print(f"Faturamento total: R$ {calcular_faturamento(vendas):.2f}")
print("Quantidade total de produtos vendidos:", calcular_quantidade(vendas))
print(f"Ticket médio por registro de venda: R$ {calcular_ticket_medio(vendas):.2f}")
