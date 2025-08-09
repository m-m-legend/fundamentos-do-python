def listaRep(lista):
    contagens = {}
    for i in lista:
        if i in contagens:
            contagens[i] += 1
        else:
            contagens[i] = 1
    
    # Construir a lista de strings no formato desejado
    N = []
    for i, cont in contagens.items():
        N.append(f'{i}^{cont}')
    
    print(N)

L = [3, 3, 3, 4, 4, 1, 1, 1]
listaRep(L)


