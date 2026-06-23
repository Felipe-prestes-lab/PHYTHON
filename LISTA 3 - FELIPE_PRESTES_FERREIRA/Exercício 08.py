#Felipe Prestes Ferreira - exercício 08

def produto_mais_caro(produtos, precos):
    maior_preco = max(precos)
    indice = precos.index(maior_preco)
    return produtos[indice]


produtos = []
precos = []

while True:
    nome = input("Digite o nome do produto (ou 'sair' para encerrar): ")

    if nome.lower() == "sair":
        break

    preco = float(input("Digite o preço do produto: "))

    produtos.append(nome)
    precos.append(preco)

if produtos:
    mais_caro = produto_mais_caro(produtos, precos)
    print(f"\nProduto mais caro: {mais_caro}")
else:
    print("Nenhum produto foi cadastrado.")