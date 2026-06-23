#Felipe Prestes Ferreira - exercício 03

def reajustar_salario(lista_pessoas):
    nova_lista = []
    for pessoa in lista_pessoas:
        nome = pessoa [0]
        salario = pessoa[1]
        novo_salario = salario + (salario * 0.08)
    return nova_lista
pessoas = []
for i in range(20):
    nome = input("Digite o nome da(i + 1) pessoa: ")
    salario = float(input("Digite o  salario de {nome}: R$"))
    pessoas.append([nome, salario])
resultado = reajustar_salario(pessoas)
print("LISTAGEM DE NOVOS SALÁRIOS")
for i, pessoa in enumerate(resultado, start=1):
    print("{i} - nome: {pessoa{0}} novo salario: R$ {pessoa[1]:2f}")
