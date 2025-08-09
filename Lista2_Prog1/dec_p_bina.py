g = int(input("Digite um número decimal: "))
aux1 = 0
aux2 = []

if g == 0:
    aux2.append(0)
elif g == 1:
    aux2.append(1)
else:
    while True:
        aux2.append(g % 2)
        g = g // 2

        if g == 1:
            aux2.append(1)  
            break

print("Representação binária:", end=" ")
for digit in aux2[::-1]:
    print(digit, end="")
    #Quando você define end=" ", está instruindo o Python a não adicionar uma nova linha após a impressão do conteúdo, mas sim imprimir um espaço em branco.
