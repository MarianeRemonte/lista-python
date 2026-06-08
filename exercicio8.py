salario = float(input("Digite o salário do funcionário: "))

if salario <= 1500:
    aumento = salario * 0.15
else:
    aumento = salario * 0.10

novo_salario = salario + aumento

print("Aumento: R$", aumento)
print("Novo salário: R$", novo_salario)