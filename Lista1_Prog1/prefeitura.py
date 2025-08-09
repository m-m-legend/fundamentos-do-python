idade = []
salárioM = 0
salárioF = 0
salário = []
M = []
F = []
maiorSalário = 0
idadeAtual = 1
while idadeAtual>0:
    idadeAtual=int(input("Qual sua idade"))
    if idadeAtual<0:
        break
    else:
        idade.append(idadeAtual)
        salárioAtual = int(input("Qual seu salário"))
        salário.append(salárioAtual)
        sexo = input("M ou F")
    
        if sexo == "M":
            salárioM += salárioAtual
            M.append(sexo)
            médiaSalarialM = salárioM/len(M) 
        else:
            salárioF += salárioAtual
            F.append(sexo)
            médiaSalarialF = salárioF/len(F) 
    
   
        if (salárioAtual>maiorSalário) and (idadeAtual<30):
            maiorSalário = salárioAtual
        

if len(M) == 0 or len(F) == 0:
    print("Está faltando informações!")
else:
    print(f'A média salarial feminina é: {médiaSalarialF}')
    print(f'A média salarial masculina é: {médiaSalarialM}')
    print(f'O maior salário é {maiorSalário}')



