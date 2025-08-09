valores = []
soma = 0
contMedia = 0
valor = int(input("Qual seu valor?"))
soma += valor
valores.append(valor)
while valor != -1:
    valor = int(input("Qual seu valor?"))
    if valor == -1:
        break
    valores.append(valor)
    soma += valor
print(valores)
print(f'A quantidade de valores lidos é: {len(valores)}')
for i in range(0, len(valores) - 1):
    pos_min = i
    for j in range(i+1, len(valores)):
        if valores[j]<valores[pos_min]:
            pos_min = j
    troca = valores[i]
    valores[i] = valores[pos_min]
    valores[pos_min] = troca
print(valores)
print(soma)
print(valores[::-1])
media = soma/len(valores)
print(media)
for k in valores:
    if k>media:
        contMedia+=1
print(f'A quantidade de valores acima da média é {contMedia}')