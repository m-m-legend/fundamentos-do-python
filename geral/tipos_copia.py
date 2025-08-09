#deep copy: alterações posteriores na cópia não alteram o vetor original
v = [2,4,6,8]
v3 = []
for i in v:
    v3.append(i)
print(v, v3)
#shallow copy: altera o vetor original
v2 = v
v2.append(5)
print(v, v2)
