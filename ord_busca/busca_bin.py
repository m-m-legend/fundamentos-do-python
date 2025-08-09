vetor = [4.5, 5.0, 5.5, 6.0, 7.5, 8.0, 8.5, 9.0, 10.0]
valor = float(input('Entre com o valor a procurar: '))
inicio = 0
fim = len(vetor)-1
achou = False
while (not achou) and (inicio <= fim):
 meio = (inicio + fim)//2
 if valor == vetor[meio]:
   achou = True
 elif valor < vetor[meio]:
   fim = meio-1 
 else:
   inicio = meio+1
if achou:
 print('Valor encontrado na posição: ', meio)
else:
 print('Valor não encontrado.')