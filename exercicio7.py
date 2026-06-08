a = float(input("Digite um valor: "))
b = float(input("Digite outro valor: "))
c = float(input("Digite outro valor: "))

if a >= b and a >= c:
    print("O maior valor é:", a)
elif b >= a and b >= c:
    print("O maior valor é:", b)
else:
    print("O maior valor é:", c)

