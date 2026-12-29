valor = float(input("valor de compra: R$"))

if valor > 500:
    percentual = 0.15
elif valor > 200:
    percentual = 0.10
elif valor > 100:
    percentual = 0.05
else:
    percentual = 0.0

desconto = valor * percentual
final = valor - desconto

print(f"valor original: R$ {valor:,.2f}")
print(f"desconto: R$ {desconto:,.2f}")
print(f"valor final: R$ {final:,.2f}")