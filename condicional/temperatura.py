temperatura=input("Voce vai digitar a temperatura em qual escala? (C/F)").upper()
if temperatura == "F":
    temperatura_f = float(input('Digite a temperatura: '))
    temperatura_final = 5/9 * (temperatura_f - 32)
    print(f"Sua temperatura final sera {temperatura_final}")
if temperatura == "C":
    temperatura_c = float(input("Digite a temperatura: "))
    temperatura_fina = (temperatura_c * 9/5) + 32
    print(f"Sua temperatura final sera {temperatura_fina}")