def analisar(vetor):
    quantidade = 0
    soma = 0 
    print("Vetor: ", vetor)
    for numero in vetor:
        if numero > 30:
            quantidade += 1
            soma += numero
    print("Quantidade de numeros maiores que 30:", quantidade)
    print("Soma dos numeros maiores que 30", soma)
vetor = []
for i in range(8):
    numero = int(input("Digite um numero:"))
    vetor.append(numero)
    analisar(vetor)