'''
#region segundo
while True:
    senha = str(input("qual é a senha? "))

    if "-" in senha:
        print("Caractere inválido")
    else:
        print(f"{senha=}")

'''
variavel_a = 1 or 0
variavel_b = 1 or 2
print(variavel_a, variavel_b)