N = int(input('Quantos elementos no vetor?'))
vetor = [0.0]*N
for i in range(0,N):
    vetor[i] = float(input("Entre com o elemento #{}: ".format(i))) 
for i in range(0, N-1):
    pos_min = i
    print(vetor)
    for j in range(i+1, N):
        if vetor[j]<vetor[pos_min]:
            pos_min = j
    troca = vetor[i]
    vetor[i] = vetor[pos_min]
    vetor[pos_min] = troca
    

