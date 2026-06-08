ano_nascimento = int(input("Digite o ano de nascimento: "))

idade = 2026 - ano_nascimento

print("Idade:", idade)

if idade >= 16:
    print("Pode votar.")
else:
    print("Não pode votar.")