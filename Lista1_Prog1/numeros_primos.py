N = int(input("Me diga a quantidade de n°s primos:"))
primos_encon = 0
num = 2
print(f"Os {N} primeiros n°s primos são:")
while primos_encon<N:
    primo = True
    for i in range(2, num):
        if num%i==0:
            primo = False
            break
    if primo:
        print(num)
        primos_encon+=1
    num+=1