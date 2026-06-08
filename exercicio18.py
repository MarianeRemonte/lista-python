salario = float(input("Digite seu salário: "))
parcela = float(input("Digite o valor da parcela: "))

limite = salario * 0.30

if parcela <= limite:
    print("Empréstimo aprovado!")
else:
    print("Empréstimo negado!")