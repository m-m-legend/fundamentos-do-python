nomes = []
preços = []
nomeAtual = input("Qual o nome do seu produto?")
nomes.append(nomeAtual)
preçoAtual = int(input("Qual o preço do seu produto?"))
preços.append(preçoAtual)
preçoMaisCaro = preçoAtual  

while nomeAtual != 'XXX':
    if preçoAtual > preçoMaisCaro:
        preçoMaisCaro = preçoAtual  
    nomeAtual = input("Qual o nome do seu produto?")
    if nomeAtual != 'XXX':
        nomes.append(nomeAtual)
        preçoAtual = int(input("Qual o preço do seu produto?"))
        preços.append(preçoAtual)

print("O preço mais caro é:", preçoMaisCaro)




        
    