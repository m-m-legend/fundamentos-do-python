A = int(input('Qual o seu primeiro termo?'))
B = int(input('Qual o seu segundo termo?'))
soma = 0
if B<=A:
    print('A tem que ser menor que B!')
else:
    for i in range(A,B):
        soma = soma + i
print(soma)