aux = 0
valorTotal = 0
for i in range(0,10):
    descrição = input('Digite a descrição:')
    qtd = int(input('Qual a quantidade?'))
    valorUni = int(input('Qual é o valor unitário?'))
    if valorUni>aux:
        aux = valorUni
    valorDinheiro = qtd*valorUni
    valorTotal = valorTotal+valorDinheiro
    
print(f'O valor total gasto é:{valorTotal}')
print(f'O valor unitário mais caro é:{aux}')
