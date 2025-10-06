coeficienteA=float(input("Digite A: "))
coeficienteB=float(input("Digite B: "))
coeficienteC=float(input("Digite C: "))

delta = coeficienteB ** 2 - (4 * coeficienteA * coeficienteC)
if delta < 0:
    print("Nao existe raiz reais")
else:
    x1 = (-coeficienteB + delta ** 0.5) / (2 * coeficienteA)
    x2 = (-coeficienteB - delta ** 0.5) / (2 * coeficienteA)
    print(f"{x1} {x2}")