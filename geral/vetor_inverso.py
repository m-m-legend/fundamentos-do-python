palavras = []
palavra = input("Qual sua palavra: ")
palavras.append(palavra)
while palavra != "sair":
    palavra = input("Qual sua palavra: ")
    palavras.append(palavra)
    if palavra == 'sair':
        palavras.pop()
print(palavras[::-1])
    
