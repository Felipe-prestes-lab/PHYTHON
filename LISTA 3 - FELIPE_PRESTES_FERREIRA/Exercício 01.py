#Felipe Prestes Ferreira - Exercício 01

def preencher_vetor():
    vetor = []

    for i in range(2, 21, 2):
        vetor.append(i)

    return vetor

pares = preencher_vetor()

print("Vetor de números pares:")
print(pares)
[2, 4, 6, 8, 10, 12, 14, 16, 18, 20]