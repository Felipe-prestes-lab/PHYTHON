#Felipe Prestes Ferreira - exercício 04

def pesquisar_numero(vetor, numero):
    for i in range(len(vetor)):
        if vetor[i] == numero:
            return i  # Retorna a posição do número
    return -1  # Retorna -1 se não encontrar


# Criando o vetor com 8 números inteiros
vetor = []

print("Digite 8 números inteiros:")

for i in range(8):
    valor = int(input(f"Número {i + 1}: "))
    vetor.append(valor)

# Solicita o número para pesquisa
numero = int(input("Digite um número para pesquisar no vetor: "))

# Chama a função de pesquisa
posicao = pesquisar_numero(vetor, numero)

# Verifica o resultado
if posicao != -1:
    print(f"O número {numero} existe na posição {posicao} do vetor.")
else:
    print(f"O número {numero} não existe no vetor.")