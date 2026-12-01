nota = input("De  0 - 20, qual foi a nossa no texte? ")
if nota.isdigit():
    nota = int(nota)
    if nota >=10:  
        print("Aprovado")
    else: print("Reprovado")
else:
    print("Escreve a nota de algarismos.")
