idade = int(input("Qual dua idade?"))
if idade < 0:
    print("Erro, idade não pode ser negativa.")
elif idade <= 12:
    print("criança")

elif idade <=17:
    print("adolescente")

elif idade <=59:
    print("adulto")

else:
    print("idoso")