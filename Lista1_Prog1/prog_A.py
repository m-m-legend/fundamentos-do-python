primeiro_termo = float(input("Digite o primeiro termo da PA: "))
razao = float(input("Digite a razão da PA: "))
n = int(input("Digite o número de termos que você deseja imprimir: "))

termos_pa = [primeiro_termo + i * razao for i in range(n)]

print(f"Os {n} primeiros termos da PA são:")
for termo in termos_pa:
    print(termo)
