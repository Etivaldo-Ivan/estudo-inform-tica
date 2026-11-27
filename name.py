print("Etivaldo Ivan Mucavele")
print("Quero dominar a programação")
curso= input("Que área queres dominar? ")
print("Boa escolha:", curso)
idade = input("Quantos anos você tem? ")
if idade.isdigit():
	idade = int(idade)
	print("Daqui a 10 anos terá: ", idade + 10, "anos")
else: print("Escreve a idade só com algarismos.")
