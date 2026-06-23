menor = 0
maior = 0

while True:
    numero = int(input("Digite um numero(Se negativo encerra o programa):"))

    if numero < 0:
        break

    if numero > maior:
        maior = numero

    else:
        menor = numero

print(f"Maior{maior}")
print(f"Menor{menor}")