# Aula 03 - Exercício 09: Identificar a maior venda
# Aluno: Carlos Alexandre Duarte Pereira
# Disciplina: Python para Data Science | Prof. Me. Daniel Vieira
# Fonte: Aula 03 - Python para Data Science.pdf (página 63)

'''
Enunciado:
Criar a função identificar_maior_venda(vendas), que recebe a lista de vendas
e retorna o nome do produto e o valor total do maior registro de venda.
'''

# Resolução
def identificar_maior_venda(vendas):
    if len(vendas) == 0:
        return None, 0

    maior_venda = vendas[0]
    maior_valor = maior_venda["quantidade"] * maior_venda["preco"]

    for venda in vendas:
        valor = venda["quantidade"] * venda["preco"]
        if valor > maior_valor:
            maior_venda = venda
            maior_valor = valor

    # Retorno os dois resultados em uma tupla.
    return maior_venda["produto"], maior_valor


vendas = []
for i in range(3):
    print(f"\nCadastro da venda {i + 1}")
    nome = input("Nome do produto: ")
    quantidade = int(input("Quantidade vendida: "))
    preco = float(input("Preço unitário: R$ "))
    venda = {"produto": nome, "quantidade": quantidade, "preco": preco}
    vendas.append(venda)

produto, valor = identificar_maior_venda(vendas)
print("Produto associado à maior venda:", produto)
print(f"Valor da maior venda: R$ {valor:.2f}")
