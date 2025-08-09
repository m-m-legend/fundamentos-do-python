lista = ['lar','abacaxi','casa','carro']
escola = {}
for i in range(len(lista)):
    escola[i] = lista[i]
print(escola)

def somaDict(dict1, dict2):
    dictFinal = {}
    for i, j in dict1.items():
        dictFinal[i] = j
    for i, j in dict2.items():
        if i in dictFinal.keys():
            dictFinal[i] = dict1[i] + j
        else:
            dictFinal[i] = j
    return dictFinal
dict1 = {}
dict2 = {}
q = 'sim'
while q == 'sim':
    chave1 = input("Nome da chave:")
    valor1 = int(input("Valor da chave: "))
    chave2 = input("Nome da chave: ")
    valor2 = int(input("Valor da chave: "))
    dict1[chave1] = valor1
    dict2[chave2] = valor2
    q = input("Continua? ")
print(somaDict(dict1, dict2))


