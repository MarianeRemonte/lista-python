tipo = input("Digite o tipo de instalação (R, C ou I): ")
consumo = float(input("Digite o consumo em kWh: "))

if tipo == "R":
    valor = consumo * 0.60
elif tipo == "C":
    valor = consumo * 0.48
elif tipo == "I":
    valor = consumo * 1.29
else:
    print("Tipo de instalação inválido!")
    valor = None

if valor is not None:
    print("Valor da conta: R$", valor)