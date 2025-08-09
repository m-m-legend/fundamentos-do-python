#exemplo com notas em uma turma
N = int(input("Quanto alunos há na turma? "))
notas = [0.0]*N
for i in range(0,N):
 notas[i] = float(input("Entre com a nota #{}: ".format(i+1))) 
print(notas)
for i in range(0,N-1):
 for j in range(i+1,N): 
    if notas[i] > notas[j]:
        troca = notas[i]
        notas[i] = notas[j]
        notas[j] = troca
print(notas)