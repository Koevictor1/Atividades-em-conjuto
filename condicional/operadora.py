minutos=int(input("Digite a quantidade de minutos: "))
plano = 50

if minutos > 100:
    minutos_excedentes = minutos - 100
    valor_total = plano + (minutos_excedentes * 2)
    print(f'Valor total = R${valor_total:.2f}')
else:
    print(f'O valor é: R${plano:.2f}')