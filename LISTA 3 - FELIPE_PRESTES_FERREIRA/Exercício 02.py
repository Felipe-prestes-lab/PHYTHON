#Felipe Prestes Ferreira - Exercício 02

def verificar_par_impar(vetor):
    for numero in vetor:
        if numero % 2 == 0:
            print(f"{numero} -> par")
        else:
            print(f"{numero} -> ímpar")
NUM = []

print("Digite 15 números inteiros:")

for i in range(15):
    valor = int(input(f"Número {i + 1}: "))
    NUM.append(valor)
verificar_par_impar(NUM)