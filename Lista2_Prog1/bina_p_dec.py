bina = (input("Qual seu binário"))
vetor = []
for i in range(0, len(bina)):
    vetor.append(int(bina[i]))
print(vetor)
inteiro = 0

aux = 0
for i in range(1, len(bina)+1):
    aux = vetor[-i]*2**(i-1)
    inteiro += aux
print(inteiro)