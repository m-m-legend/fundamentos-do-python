def mat():
    linhas = int(input('Linhas: '))
    colunas = int(input('Colunas: '))
    matriz = [[int(input(f'Elemento[{i}][{j}]: '))
    for j in range(colunas)] for i in range(linhas)]

    for i in matriz:
        for j in i:
            print(j, end = ' ')
        print()
    return matriz


def mat10(mat):
    cont = 0
    for i in range(len(mat)):
        for j in range(len(mat[0])):
            if mat[i][j]>10:
                cont += 1
    print(cont)
    


    
mat1 = mat()
mat10(mat1)


