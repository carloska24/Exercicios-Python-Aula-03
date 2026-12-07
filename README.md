# Aula 03 — Exercícios de Python

- **Aluno:** Carlos Alexandre Duarte Pereira
- **Curso:** Data Science & Big Data Aplicados na Indústria
- **Disciplina:** Python para Data Science
- **Professor:** Me. Daniel Vieira

Resolução dos **10 exercícios da Aula 03**, sobre listas, tuplas, dicionários e funções, conforme as páginas 54 a 64 do [PDF do professor](Aula%2003%20-%20Python%20para%20Data%20Science.pdf).

## Orientação para a correção

Cada atividade está identificada em um arquivo `.py` independente, com nome do aluno, referência e enunciado. Os links abaixo dão acesso direto às resoluções. Também há um notebook por exercício, com uma explicação curta e exemplo de execução.

Os exercícios seguem a sequência do material: cadastro de vendas, indicadores, meta comercial, categorias fixas, cadastro de produtos, lista de dicionários e funções para gerar um relatório gerencial.

## Atividades

| Nº no PDF | Atividade | Script | Notebook | Página |
| :---: | :--- | :--- | :--- | :---: |
| 01 | Cadastro de cinco vendas | [Abrir script](Exercicios/ex01_cadastro_vendas.py) | [Abrir notebook](notebooks/exercicios/Exercicio01_Aula03.ipynb) | 54 |
| 02 | Total, média, maior e menor venda | [Abrir script](Exercicios/ex02_indicadores_vendas.py) | [Abrir notebook](notebooks/exercicios/Exercicio02_Aula03.ipynb) | 55 |
| 03 | Meta de R$ 500,00 por venda | [Abrir script](Exercicios/ex03_meta_vendas.py) | [Abrir notebook](notebooks/exercicios/Exercicio03_Aula03.ipynb) | 56 |
| 04 | Seleção de categoria em uma tupla | [Abrir script](Exercicios/ex04_categorias_tupla.py) | [Abrir notebook](notebooks/exercicios/Exercicio04_Aula03.ipynb) | 57–58 |
| 05 | Cadastro de produto em um dicionário | [Abrir script](Exercicios/ex05_cadastro_produto.py) | [Abrir notebook](notebooks/exercicios/Exercicio05_Aula03.ipynb) | 59 |
| 06 | Cadastro de três vendas | [Abrir script](Exercicios/ex06_cadastro_tres_vendas.py) | [Abrir notebook](notebooks/exercicios/Exercicio06_Aula03.ipynb) | 60 |
| 07 | Faturamento e quantidade de produtos | [Abrir script](Exercicios/ex07_faturamento_quantidade.py) | [Abrir notebook](notebooks/exercicios/Exercicio07_Aula03.ipynb) | 61 |
| 08 | Funções de faturamento, quantidade e ticket médio | [Abrir script](Exercicios/ex08_funcoes_vendas.py) | [Abrir notebook](notebooks/exercicios/Exercicio08_Aula03.ipynb) | 62 |
| 09 | Função para identificar a maior venda | [Abrir script](Exercicios/ex09_maior_venda.py) | [Abrir notebook](notebooks/exercicios/Exercicio09_Aula03.ipynb) | 63 |
| 10 | Relatório gerencial | [Abrir script](Exercicios/ex10_relatorio_gerencial.py) | [Abrir notebook](notebooks/exercicios/Exercicio10_Aula03.ipynb) | 64 |

## Organização

```text
Exercicios-Python-Aula-03/
├── README.md
├── Aula 03 - Python para Data Science.pdf
├── Exercicios/                # Exercícios 01 a 10 em Python
├── notebooks/
│   └── exercicios/            # Exercícios 01 a 10 com explicações
├── requirements.txt           # Kernel para os notebooks
└── .gitignore
```

## Como executar os programas

Os exercícios utilizam recursos básicos do Python e não precisam de bibliotecas externas.

1. Baixe este repositório em **Code → Download ZIP** e extraia os arquivos, ou clone pelo Git.
2. Abra a pasta no VS Code ou no terminal.
3. Execute um arquivo por vez e responda às solicitações:

```powershell
python Exercicios/ex01_cadastro_vendas.py
python Exercicios/ex04_categorias_tupla.py
python Exercicios/ex10_relatorio_gerencial.py
```

Use ponto nos valores decimais, como `85.50`, e inteiros para quantidades e estoque. As entradas devem ser números válidos; vendas, preços e quantidades devem ser não negativos. No exercício 4, o índice deve ser um inteiro de **0 a 4**, conforme as categorias mostradas na tela.

Quando uma atividade continua uma anterior, o cadastro é repetido para que o arquivo funcione sozinho. O exercício 10 reúne as funções desenvolvidas nos exercícios 8 e 9.

## Como usar os notebooks

Os notebooks podem ser lidos diretamente no GitHub. Para executar, abra no VS Code, Jupyter ou Google Colab, selecione um kernel Python 3 e digite os dados solicitados. A transcrição ao final de cada notebook é um exemplo em texto.

Para preparar um ambiente local para os notebooks no VS Code:

```powershell
python -m venv .venv
.venv/Scripts/python.exe -m pip install -r requirements.txt
```

Selecione `.venv/Scripts/python.exe` como kernel. Os arquivos `.py` podem ser executados sem essa instalação de bibliotecas.

## Exemplos de resultados

- Para as vendas `150, 350, 280, 500, 720`, o total é **R$ 2.000,00**, a média é **R$ 400,00**, a maior venda é **R$ 720,00** e a menor é **R$ 150,00**. Duas vendas atingem a meta de R$ 500,00, equivalendo a **40%**.
- No exemplo de três vendas — 10 sensores de temperatura a R$ 85,00, 5 sensores de vibração a R$ 250,00 e 3 CLPs a R$ 1.800,00 — o relatório mostra **3 registros**, **18 produtos**, faturamento de **R$ 7.500,00**, ticket médio de **R$ 2.500,00** e maior venda de **R$ 5.400,00**, referente ao CLP.

O ticket médio é o faturamento dividido pelo número de registros de venda. A maior venda compara o total de cada registro (`quantidade * preco`); em caso de empate, a função retorna o primeiro cadastrado. Para uma lista vazia, as funções de indicadores retornam zero, e a função de maior venda retorna `(None, 0)`.

## Conferência

Os 10 programas e o código dos 10 notebooks foram executados com Python e entradas de demonstração. Também foram conferidos limites da meta, índices inválidos, listas vazias e empates. As transcrições foram comparadas às saídas dos programas. Essa conferência não utilizou uma sessão Jupyter ou Colab.

## Referência

VIEIRA, Daniel. *Aula 03 — Python para Data Science*. Material da disciplina, páginas 54 a 65.
