glicose=float(input("Digite a sua glicose: "))

if glicose <= 100:
    print("Seu percentual de glicose esta normal")
elif glicose <= 140: 
    print("Seu percentual de glicose esta elevado")
else:
    print("Voce esta com diabetes ")