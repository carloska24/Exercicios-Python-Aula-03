# Exercício 04 - Categorias de produtos
# Carlos Alexandre Duarte Pereira

categorias = (
    "Sensores",
    "Motores elétricos",
    "Controladores industriais",
    "Inversores de frequência",
    "Equipamentos de automação"
)

print("Categorias disponíveis:")
for i in range(len(categorias)):
    print(f"{i} - {categorias[i]}")

try:
    indice = int(input("Digite o índice da categoria (0 a 4): "))
    if 0 <= indice < len(categorias):
        print("Categoria selecionada:", categorias[indice])
    else:
        print("Índice inválido. Escolha um número de 0 a 4.")
except ValueError:
    print("Índice inválido. Digite um número inteiro de 0 a 4.")
