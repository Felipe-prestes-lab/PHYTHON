#Felipe Prestes Ferreira - exercício 09

def analisar_temperaturas(lista_celsius):
    lista_fahrenheit = []

    for temp in lista_celsius:
        fahrenheit = temp * 1.8 + 32
        lista_fahrenheit.append(fahrenheit)

    return lista_fahrenheit


temperaturas_celsius = []

quantidade = int(input("Quantas temperaturas deseja informar? "))

for i in range(quantidade):
    temp = float(input(f"Temperatura {i + 1} (°C): "))
    temperaturas_celsius.append(temp)

temperaturas_fahrenheit = analisar_temperaturas(temperaturas_celsius)

print("\nConversão de temperaturas:")
for i in range(len(temperaturas_celsius)):
    print(f"{temperaturas_celsius[i]:.1f} °C = {temperaturas_fahrenheit[i]:.1f} °F")