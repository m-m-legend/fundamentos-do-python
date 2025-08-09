lista = []
listaLetra = []
aux = 0
letra = input('Qual sua letra?')
while aux == 0:
    palavra = input('Qual sua palavra?')
    lista.append(palavra)
    if palavra[0] == letra:
        listaLetra.append(palavra)
    aux = int(input('Continua? (0 p/ sim)'))
print(lista)
print(listaLetra)