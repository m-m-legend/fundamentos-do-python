numeros = []
numero = int(input("Digite um número inteiro:"))
contPar = 0
contImpar = 0
if numero%2 ==0:
    contPar = contPar+1
else:
    contImpar = contImpar+1
numeros.append(numero)

if numero%2 == 0:
    somaPar = numero
else:
    somaPar = 0
while numero != 0:
    numero = int(input("Digite um número inteiro:"))
    numeros.append(numero)
    if numero%2 == 0 and numero!=0:
        contPar = contPar+1
        somaPar = somaPar + numero 
    elif numero!=0:
        contImpar = contImpar+1
if numeros[-1] == 0:
    numeros.pop()
    
mediaPar = somaPar/contPar
print(contPar)
print(numeros)
print(mediaPar)
print(f'A quantidade de números pares é {contPar}, e a quantidade de números impares é {contImpar}')




