import numpy as np

def obter_cofator(matriz, p, q, n):
    i = 0
    j = 0
    temp = np.zeros((n-1, n-1))
    for linha in range(n):
        for coluna in range(n):
            if linha != p and coluna != q:
                temp[i][j] = matriz[linha][coluna]
                j += 1
                if j == n-1:
                    j = 0
                    i += 1
    return temp

def determinante(matriz, n):
    if n == 1:
        return matriz[0][0]
    
    if n == 2:
        return matriz[0][0]*matriz[1][1] - matriz[0][1]*matriz[1][0]
    
    det = 0
    sinal = 1
    for coluna in range(n):
        cofator = obter_cofator(matriz, 0, coluna, n)
        det += sinal * matriz[0][coluna] * determinante(cofator, n-1)
        sinal = -sinal
    return det

def main():
    ordem = int(input("Digite a ordem da matriz: "))
    matriz = np.zeros((ordem, ordem))
    
    print(f"Digite os elementos da matriz {ordem}x{ordem}:")
    for i in range(ordem):
        for j in range(ordem):
            matriz[i][j] = float(input(f"Elemento [{i+1}][{j+1}]: "))
    
    resultado = determinante(matriz, ordem)
    print(f"O determinante da matriz é: {resultado}")

if __name__ == "__main__":
    main()
