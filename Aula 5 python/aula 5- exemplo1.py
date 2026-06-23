
produtos = ["Notebook","Mouse","Teclado","Fone"]

print(produtos[2])

print(produtos)

produtos[1] = "microfone"

print(produtos)

tamanho = len(produtos)

#Aqui está mostrando a quarta posição
print("Quantidade de indices no array:",tamanho)

#Aqui está mostrando a terceira posição
ultimo_valor = tamanho -1
print("Ultimo valor")
print("Quantidade de índices no array:",produtos[ultimo_valor])

for produto in produtos:
    print(produto)

produtos = ["Notebook", "Mouse", "Teclado"]
for i in range(len(produtos)):
    print(i, produtos[i])

    

