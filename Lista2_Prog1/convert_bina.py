v = ["101","010","110", "100", "001", "111", "011"]
v2 = []
vet = []
for j in range(0, len(v)):
    bina = v[j]
    v2 = []
    for i in range(0, len(bina)):
        v2.append(int(bina[i]))
    inteiro = 0
    aux = 0
    for i in range(1, len(v2)+1):
        aux = v2[-i]*2**(i-1)
        inteiro += aux
    vet.append(inteiro)
    print(inteiro)
    print(v2)
print(vet)
for i in range(0, len(vet)-1):
    pos_min = i
    for j in range(i+1, len(vet)):
        if vet[j]<vet[pos_min]:
            pos_min = j
    troca = vet[i]
    vet[i] = vet[pos_min]
    vet[pos_min] = troca
print(vet)
vetFinal = []
www = ""
for i in vet:
    while True:
        if i ==1:
            www = str(i%2) + www
            i = i//2
            www = '{:0>3}'.format(www)
            vetFinal.append(www)
            www = ""
            break
        www = str(i%2) + www
        i = i//2
print(vetFinal)
# Definição da lista de números binários v:

# Uma lista de strings contendo representações binárias é fornecida.
# Conversão de cada número binário para inteiro:


# Um loop for é usado para iterar sobre os elementos da lista v.
# Para cada string binária na lista, converte-se para uma lista de inteiros chamada v2.
# Em seguida, um loop é usado para converter essa lista de inteiros de volta para um número inteiro, considerando a representação binária.
# O número inteiro resultante é armazenado em uma lista chamada vet.
# Durante a conversão do binário para inteiro, os valores intermediários são impressos para fins de depuração.

# Ordenação dos números inteiros:
# A lista vet contendo os números inteiros é ordenada em ordem crescente usando o algoritmo de ordenação de seleção.
# Conversão dos números inteiros de volta para binário:
# Um loop é usado para iterar sobre os números inteiros ordenados em vet.
# Cada número inteiro é convertido de volta para binário e armazenado na lista vetFinal.
# Durante a conversão, os números binários são formatados para terem três dígitos usando '{:0>3}'.format(www).
# O resultado final é armazenado na lista vetFinal.

# Impressão do resultado final:
# A lista vetFinal, contendo os números binários ordenados, é impressa.