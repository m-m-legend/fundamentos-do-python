def ler():
    linhas = int(input("Linhas:"))
    colunas = int(input("Colunas:"))
    matrix = [[int(input(f'Elemento [{i}, {j}]: ')) for j in range(colunas)] for i in range(linhas)]
    return matrix
def escrever(matrix):
    for i in matrix:
        for j in i:
            print(j, end=' ')
        print()
def transposta(matriz):
    matriz_nova = [[matriz[j][i] for j in range(len(matriz))] for i in range(len(matriz[0]))]
    return matriz_nova
'''EX 1
pontuacoes_personagens = ler()
for i in pontuacoes_personagens:
    print(f'Media{i}: {sum(i)/len(i)}')

    EX 2
matriz_identidade_intergalatica = ler()
verdadeiro = True
for j in range(len(matriz_identidade_intergalatica[j])):
    if i == j and matriz_identidade_intergalatica[i][j] != 1:
        verdadeiro = False
    elif i != i and matriz_identidade_intergalatica[i][j] != 0:
        verdadeiro = False
    else:
        pass
if verdadeiro:
    print("É a matriz intergalatica!")
else:
    print("Não é a matriz intergalatica!")'''

escrever(transposta(ler()))