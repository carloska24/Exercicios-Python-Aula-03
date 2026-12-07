# Exercício 09 - Maior venda
# Carlos Alexandre Duarte Pereira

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
print("Produto associado à maior venda:", produto)
print(f"Valor da maior venda: R$ {valor:.2f}")
