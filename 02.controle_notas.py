nome_aluno = input("Digite o nome do aluno: ")
soma = 0.0
nota = 0.0
novas_notas = 'sim'
quantidade_notas = 0.0

while novas_notas == 'sim':
    nota = float(input("Digite uma nota: "))
    soma = soma + nota
    quantidade_notas = quantidade_notas + 1
    novas_notas = input("Deseja adicionar outra nota? ")

media = soma / quantidade_notas
print(F"A media de notas do aluno {nome_aluno} é {media}")
