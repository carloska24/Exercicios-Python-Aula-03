# Exercício 10 - Relatório de vendas
# Carlos Alexandre Duarte Pereira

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

print("\nRELATÓRIO GERENCIAL DE VENDAS")
print("Quantidade de vendas realizadas:", len(vendas))
print("Quantidade total de produtos vendidos:", calcular_quantidade(vendas))
print(f"Faturamento total: R$ {calcular_faturamento(vendas):.2f}")
print(f"Ticket médio por registro de venda: R$ {calcular_ticket_medio(vendas):.2f}")
print("Produto associado à maior venda:", produto)
print(f"Valor da maior venda: R$ {valor:.2f}")
