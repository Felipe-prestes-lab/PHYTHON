#Felipe Prestes Ferreira - exercício 06

def calcular_media_e_situacao(nota1, nota2):
    media = (nota1 + nota2) / 2

    if media >= 6:
        situacao = "Aprovado"   
    else:
        situacao = "Reprovado"  

    return media, situacao

alunos = []

for i in range(15):
    print(f"Aluno {i + 1}")

    nome = input("Digite o nome do aluno: ")
    nota1 = float(input("Digite a nota da Prova 1: "))
    nota2 = float(input("Digite a nota da Prova 2: "))

    media, situacao = calcular_media_e_situacao(nota1, nota2)
    aluno = {
        "nome": nome,
        "media": media,
        "situacao": situacao}

    alunos.append(aluno)

print("LISTAGEM DOS ALUNOS")

for aluno in alunos:
    print(f"Nome: {aluno['nome']}")
    print(f"Média: {aluno['media']:.2f}")
    print(f"Situação: {aluno['situacao']}")
    print("-" * 30)