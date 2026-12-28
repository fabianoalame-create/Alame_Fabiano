reais = float(input("Quantos reais você tem? R$ "))
cotacao = float(input("Cotação do dólar hoje: "))

dolares = reais / cotacao

print(f"R$ {reais:.2f} valem US$ {dolares:.2f} ")