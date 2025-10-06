preco = float(input('Digite o preço unitario do produto: '))
quantidade = int(input('Digite a quantidade comprada: '))
total = preco * quantidade
dinheiro = float(input('Digite o dinheiro do cliente: '))

troco = dinheiro - total

if troco > 0:
    print(troco)
elif troco < 0:
    print(f'Troco insuficiente {troco}')
else:
    print("Sem troco")