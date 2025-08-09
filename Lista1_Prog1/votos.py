joão = 0
josé = 0
maria = 0
pedro = 0
branco = 0
nulo = 0
totalEleitores = 20.000
for i in range(totalEleitores):
    voto = int(input('Digite seu voto:'))
    if voto == 0:
        branco += 1
    elif voto == 1:
        josé += 1
    elif voto == 2:
        maria += 1
    elif voto == 3:
        pedro += 1
    elif voto == 4:
        joão += 1
    else:
        nulo += 1
print(f'Qtd votos Pedro = {pedro}, qtd votos João = {joão}, qtd votos José = {josé}, qtd votos Maria = {maria}, nulo = {nulo}, branco = {branco}')
