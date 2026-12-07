# Aula 03 - Exercício 04: Categorias em uma tupla
# Aluno: Carlos Alexandre Duarte Pereira
# Disciplina: Python para Data Science | Prof. Me. Daniel Vieira
# Fonte: Aula 03 - Python para Data Science.pdf (páginas 57 e 58)

'''
Enunciado:
Armazenar as cinco categorias fixas em uma tupla, exibir as categorias,
solicitar um índice, verificar se ele é válido e mostrar a seleção.
'''

# Resolução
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

# Uso os índices de 0 a 4 que foram mostrados na tela.
try:
    indice = int(input("Digite o índice da categoria (0 a 4): "))
    if 0 <= indice < len(categorias):
        print("Categoria selecionada:", categorias[indice])
    else:
        print("Índice inválido. Escolha um número de 0 a 4.")
except ValueError:
    print("Índice inválido. Digite um número inteiro de 0 a 4.")
