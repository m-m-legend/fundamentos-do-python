vetor = []
q = 0
n = int(input("Qual o tamanho do seu vetor?"))
while q <n:
    elemento = int(input(f"Me diga seu elemento {q}:"))
    vetor.append(elemento)
    q += 1
    
print(vetor)

crescente = True
for i in range(len(vetor) - 1):
    if vetor[i] > vetor[i + 1]:
        crescente = False
        break

if crescente:
    print("A lista está em ordem crescente.")
else:
    print("A lista não está em ordem crescente.")
    for i in range(1, len(vetor)):
        x= vetor[i]
        j = i - 1
        while j >= 0 and vetor[j] > x:
            vetor[j + 1] = vetor[j]
            j -= 1
        vetor[j + 1] = x

    print("Lista ordenada em ordem crescente:", vetor)
