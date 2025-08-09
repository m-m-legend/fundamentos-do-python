def mat():
    linhas = int(input("Linhas: "))
    colunas = int(input("Colunas: "))
    matrix = [[int(input(f'Elemento[{i}][{j}]:')) for j in range(colunas)] for i in range(linhas)]
    return matrix
def escrever(matrix):
    for i in matrix:
        for j in i:
            print(j, end = ' ')
        print()
def somaMat(mat1, mat2):
    if len(mat1) == len(mat2) and len(mat1[0]) == len(mat2[0]):
        soma = [[mat1[i][j] + mat2[i][j] for j in range(len(mat1[0]))] for i in range(len(mat1))]
    else:
        print("As matrizes são de ordens diferentes.")
    for i in soma:
        for j in i:
            print(j, end = ' ')
        print()
# somaMat(mat(), mat())

def escalarMat(n, mat):
    matrizEscalar = [[n*mat[i][j] for j in range(len(mat[0]))] for i in range(len(mat))]
    for i in matrizEscalar:
        for j in i:
            print(j, end = ' ')
        print()
# escalarMat(2, mat())

def transposta(mat):
    mat_transposta = [[mat[j][i] for j in range(len(mat))] for i in range(len(mat[0]))]
    for i in mat_transposta:
        for j in i:
            print(j, end = " ")
        print()

matInicial1 = mat()

transposta(matInicial1)
def simetria(mat1, mat2):
    if len(mat1) != len(mat1[0]) or len(mat2) != len(mat2[0]):
        print("As matrizes não são quadradas, portanto não podem ser simétricas.")
        return
    
    transposta_mat1 = [[mat1[j][i] for j in range(len(mat1))] for i in range(len(mat1[0]))]
    
    if transposta_mat1 == mat2:
        print("As matrizes são simétricas.")
    else:
        print("As matrizes não são simétricas.")

# Exemplo de uso:
matriz1 = [[1, 2, 3],
           [2, 4, 5],
           [3, 5, 6]]

matriz2 = [[1, 2, 3],
           [2, 4, 5],
           [3, 5, 6]]

simetria(matriz1, matriz2)






