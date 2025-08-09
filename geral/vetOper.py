def vetOrto(vet1, vet2):
    ortogonal = False
    if len(vet1) == len(vet2):
        soma = 0
        for i in range(0, len(vet1)):
            mult = vet1[i]*vet2[i]
            soma = mult+soma
    else:
        print('Matrizes de ordens diferentes. ')
    if soma == 0:
        print('Vetores ortogonais. ')
        return True
    else:
        return False
    
vet1 = [1,0,-1]
vet2 = [1,1,1]
print(vetOrto(vet1,vet2))

def vetorRot(v,n):
    n = n%len(v)
    v[:] = v[-n:] + v[:-n]
vet = [1,2,3,4]
vetorRot(vet,3)
print(vet)
