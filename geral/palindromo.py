def checaString(string):
    palindromo = True
    palImpar = []
    if len(string)%2 == 0:
        for i in range(0, len(string)):
            if string.count(string[i])%2 != 0:
                palindromo = False
    else:
        for i in range(0, len(string)):
            if string.count(string[i])%2 == 1:
                palImpar.append(string[i])
    if len(palImpar)%2 == 0:
        palindromo = False
    if palindromo:
        print('É palíndromo.')
    else:
        print('Não é palindromo. ')

checaString('casa')