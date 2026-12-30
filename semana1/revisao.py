nome = input("Nome do cliente:")
fotos = int(input("Quantas fotos?"))
preco = float(input("Preço por foto:"))

total = fotos * preco

if total > 500:
    desconto = total * 0.10
else:
    desconto = 0

final = total - desconto

print (f"Cliente: {nome}")
print (f"Total: R$ {total:.2f}")
print (f"Desconto: R$ {desconto:.2f}")
print (F"Valor final: R$ {final:.2f}")