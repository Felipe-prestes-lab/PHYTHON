"""Exercicio 01
"""nome = str(input("Digite o seu nome: "))
idade = int(input("Digite a sua idade: "))

print (f"Olá {nome}! Você tem {idade} anos.")"""

#Exercicio 02
"""numero_inteiro = int(input("Digite um número inteiro: "))
numero_inteiro2 = int(input("Digite outro número inteiro: "))

soma = numero_inteiro + numero_inteiro2
subtracao = numero_inteiro - numero_inteiro2
multiplicacao = numero_inteiro * numero_inteiro2
divisao = numero_inteiro / numero_inteiro2

if soma > 20:
    print ("Soma alta!")
elif soma == 20:
    print ("Soma Exata!")
else:
    print("Soma Baixa!")

print(f"A soma é {soma}")
print(f"A subtração {subtracao}")
print (f"A multiplicação é {multiplicacao}")
print(f"A divisão é {divisao: .1f}")
"""

#Exercicio 03
"""for num1 in range(11):
    print (f"Tabuada do {num1}")
    for num2 in range (11):
        resultado = num1 * num2
        print(f"{num1} x {num2} = {resultado}")"""

#Exercicio 4
"""lista_nota = [7.5, 8.0, 6.5, 9.0]

def calcular_media(lista_nota):
    lista_nota = [7.5, 8.0, 6.5, 9.0]
    media = sum(lista_nota) / 4
    return media


print(f"A media da lista é {calcular_media(lista_nota): .2f}")

if calcular_media(lista_nota) <= 6:
    print ("Recuperação")
else:
    print("Aprovado")"""


#Exercicio 5
"""frutas = []

for valor in range(4):
    adicionar_frutas = str(input("Digite o nome de uma fruta: "))

    frutas.append(adicionar_frutas)

print (frutas)

print (f"Aqui está o primeiro item: {frutas[0]}")

print (f"Aqui está o ultimo item: {frutas[3]}")

valor_removido = frutas.pop(1)
print (frutas)

frutas.sort()

print (frutas)"""