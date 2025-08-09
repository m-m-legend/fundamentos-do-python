N = int(input("Quantidade de elementos:"))
vetor = [0.0]*N
for i in range(0,N):
    vetor[i] = float(input("Entre com o elemento #{}:".format(i+1)))
print(vetor)
for i in range(0, N-1):
    for j in range(i+1,N):
        if vetor[j]>vetor[i]:
            aux = vetor[i]
            vetor[i] = vetor[j]
            vetor[j] = aux
    print(vetor)