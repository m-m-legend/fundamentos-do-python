def soma(a,b):
    s = a+b
    return s
def trian(N):
    for i in range(1, N+1):
        for j in range(0, i):
            print(i, end = ' ')
        print()
trian(3)

def verPref(pref, palavra):
    Pref = True
    for i in range(0, len(pref)):
        if pref[i] != palavra[i]:
            Pref = False
        if Pref == True:
            print('É prefixo')
        else:
            print('Não é prefixo.')
def analiseVetores(a,b):
    c = []
    for i in a:
        if i not in b:
            if i not in c:
                c.append(i)
    print(f'O vetor dos valores que estão em A mas não estão em B é {c}.')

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

def valorMatriz(valor, mat):
    for i in range(0, len(mat)):
        for j in range(0, len(mat[0])):
            if mat[i][j] == valor:
                print(f'O número se encontra na posição [{i}][{j}] da matriz.')

def filtroDic(dic1, dic2):
    dicFinal1 = {}
    dicFinal2 = {}
    for i in dic1:
        if dic1[i]>=2:
            dicFinal1[i] = dic1[i]
    print(dicFinal1)
    for i in dic2:
        if dic2[i]>=2:
            dicFinal2[i] = dic2[i]
    print(dicFinal2)

N = {'b':2, 'a':3, 'd':1}
P = {'e':5}
filtroDic(N,P)

def invertDic(dic):
    dicInvert = {}
    for i, j in dic.items():
        dicInvert[j] = i
    print(dicInvert)

def encontraValor(dic, valor):
    for i,j in dic.items():
        if j == valor:
            print(f'O seu valor tem chave {i}.')
encontraValor(N,3)


