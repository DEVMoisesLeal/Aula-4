def soma():
    numero1 = float(input("Digite o primeiro numero: "))
    numero2 = float(input("Digite o segundo numero: "))
    print(F"A Soma dos seus numeros é", numero1 + numero2)

def subtracao():
    numero1 = float(input("Digite o primeiro numero: "))
    numero2 = float(input("Digite o segundo numero: "))
    print ("A subtração dos seus numeros é", numero1 - numero2)

def multiplicacao():
    numero1 = float(input("Digite o primeiro numero: "))
    numero2 = float(input("Digite o segundo numero: "))
    print ("A multiplicação dos seus numeros é", numero1 * numero2)

def divisao():
    numero1 = float(input("Digite o primeiro numero: "))
    numero2 = float(input("Digite o segundo numero: "))
    print ("A divisão dos seus numeros é", numero1 / numero2)

def pares():
    par = 0
    loop = 1
    quantidade = int(input("Quantos pares você quer? "))
    while loop <= quantidade:
        print (par + 2)
        par += 2
        loop += 1

def impares():
    impar = -1
    loop = 1
    quantidade = int(input("Quantos impares você quer? "))
    while loop <= quantidade:
        print (impar + 2)
        impar = impar + 2
        loop = loop + 1
    

def somatorios():
    somatorio = 0
    soma = 0
    loop = 1
    quantidade = int(input("Digite um numero para o somátorio: "))
    while loop <= quantidade:
        soma = soma + 1
        somatorio = somatorio + soma
        loop = loop + 1
    print (somatorio)

def fatoriais():
    fatorial = 1
    produto = 0
    loop = 1
    quantidade = int(input("Digite um numero para o fatorial: "))
    while loop <= quantidade:
        produto = produto + 1
        fatorial = fatorial * produto
        loop = loop + 1
    print (fatorial)

while True:
    print (" ")
    print ("CALCULADORA")
    print (" ")
    print ("1 - Adição")
    print ("2 - Subtração")
    print ("3 - Multiplicação")
    print ("4 - Divisão")
    print ("5 - Pares")
    print ("6 - Impares")
    print ("7 - Somatórios")
    print ("8 - Fatorial")
    print ("0 - Sair")

    opcao = input("Escolha uma opção: ")
    
    if opcao == "1":
        soma()
    elif opcao == "2":
        subtracao()
    elif opcao == "3":
        multiplicacao()
    elif opcao == "4":
        divisao()
    elif opcao == "5":
        pares()
    elif opcao == "6":
        impares()
    elif opcao == "7":
        somatorios()
    elif opcao == "8":
        fatoriais()
    elif opcao == "0":
        print("Saindo do Sistema...")
        break
    else:
        print("Opção Inválida, tente novamente! ")