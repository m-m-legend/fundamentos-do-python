import random
meses = ['Janeiro', 'Fevereiro', 'Março', 'Abril', 'Maio', 'Junho', 'Julho', 'Agosto', 'Setembro', 'Outubro', 'Novembro', 'Dezembro']
temperaturasMedias = []
q = 0
soma = 0
while q<12:
    temperatura = float(input(f"Qual é a temperatura média do mês de {meses[q]}?"))
    q+= 1
    temperaturasMedias.append(temperatura)
    soma += temperatura
media = soma/12
print(f'A temperatura média anual é {media}.')
for i in range(0,12):
    if temperaturasMedias[i]>media:
        print(f'Um mês de temperatura média maior que a anual é {meses[i]} e sua temperatura média é {temperaturasMedias[i]}')
if temperaturasMedias[i]<=media:
        print("Nenhuma temperatura média mensal é maior que a anual.")   
     
