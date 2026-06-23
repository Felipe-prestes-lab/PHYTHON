
lista_nomes = []
lista_idades = []

def adicionar_valor():
    escolha_adicionar = input("Escolha, quer adicionar nome(1) ou idade (2)?")

    if escolha_adicionar ==1:
        nome_adicionado = input("Qual é o nome?")
        lista_nome.append(nome_adicionado)
    