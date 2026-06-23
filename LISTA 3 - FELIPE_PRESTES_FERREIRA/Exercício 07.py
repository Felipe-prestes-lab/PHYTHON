#Felipe Prestes Ferreira - exercício 07

def analisar_vetor(vetor):
    media = sum(vetor) / len(vetor)

    multiplos_5 = 0
    entre_10_e_30 = 0

    for numero in vetor:
        if numero % 5 == 0:
            multiplos_5 += 1

        if 10 < numero < 30:
            entre_10_e_30 += 1

    maior = max(vetor)
    menor = min(vetor)

    print("\nResultados:")
    print(f"Média do vetor: {media:.2f}")
    print(f"Quantidade de múltiplos de 5: {multiplos_5}")
    print(f"Quantidade de números maiores que 10 e menores que 30: {entre_10_e_30}")
    print(f"Maior número: {maior}")
    print(f"Menor número: {menor}")


def preencher_vetor():
    vetor = []

    print("Digite 10 números inteiros:")
    for i in range(10):
        numero = int(input(f"Elemento {i + 1}: "))
        vetor.append(numero)

    return vetor

vetor = preencher_vetor()
analisar_vetor(vetor)