valor=int(input("Digite um numero: "))
valor1=int(input("Digite outro numero: "))
valor2=int(input("Digite outro numero: "))

menor = valor

if valor1 < menor:
    menor = valor1

if valor2 < menor:
    menor = valor2

print(menor)