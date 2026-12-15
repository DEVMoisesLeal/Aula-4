nome_digitado = input ("Digite o nome: ")
nome_cadastrado = 'Moisés'
senha_digitada = input("Digite sua senha: ")
senha_cadastrada = '123'


while senha_digitada != senha_cadastrada or nome_digitado != nome_cadastrado:
    print("Senha Incorreta! Tente novamente. ")
    nome_digitado = input("Digite seu nome novamente: ")
    senha_digitada = input("Digite sua senha novamente: ")

print(F"Bem-Vindo as Sistema {nome_cadastrado}...")