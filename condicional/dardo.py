dardo1=float(input("Digite a primeira distancia do dardo: "))
dardo2=float(input("Digite a segunda distanca do dardo: "))
dardo3=float(input("Digite a terceira distancia do dardo: "))

maior = dardo1

if dardo1 > maior:
    maior = dardo1

if dardo2 > maior:
    maior = dardo2

if dardo3 > maior:
    maior = dardo3
print(maior)