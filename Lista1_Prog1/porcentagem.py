respostas = []
resposta = input("Qual sua resposta?")
respostas.append(resposta)
while resposta!="F":
    if resposta == "F":
        break
    resposta = input("Qual sua resposta?")
    respostas.append(resposta)
contS = respostas.count("S")
contN = respostas.count("N")
contTotal = contS+contN

Pn = contN/contTotal*100
Ps = contS/contTotal*100
print(Pn)
print(Ps)




