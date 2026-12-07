# Exercício 05 - Cadastro de produto
# Carlos Alexandre Duarte Pereira

codigo = input("Código do produto: ")
nome = input("Nome do produto: ")
categoria = input("Categoria: ")
preco = float(input("Preço unitário: R$ "))
estoque = int(input("Quantidade em estoque: "))

produto = {
    "codigo": codigo,
    "nome": nome,
    "categoria": categoria,
    "preco": preco,
    "estoque": estoque
}

print("\nDados do produto cadastrado:")
print("Código:", produto["codigo"])
print("Nome:", produto["nome"])
print("Categoria:", produto["categoria"])
print(f"Preço unitário: R$ {produto['preco']:.2f}")
print("Quantidade em estoque:", produto["estoque"])
