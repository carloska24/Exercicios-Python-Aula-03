# Aula 03 - Exercício 05: Cadastro de produto em um dicionário
# Aluno: Carlos Alexandre Duarte Pereira
# Disciplina: Python para Data Science | Prof. Me. Daniel Vieira
# Fonte: Aula 03 - Python para Data Science.pdf (página 59)

'''
Enunciado:
Solicitar código, nome, categoria, preço unitário e quantidade em estoque
de um produto. Armazenar as informações em um dicionário e exibir os dados.
'''

# Resolução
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
