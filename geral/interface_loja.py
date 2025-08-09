produtos = []
qtdProdutos = []
while True:
    print('1 - Adicionar produto')
    print('2 - Remover produto')
    print('3 - Exibir estoque')
    print('4 - Sair do programa')
    valor = int(input("O que deseja fazer?"))
    if valor == 1:
        produto = input("Produto: ")
        produtos.append(produto)
        qtd = int(input('Quantos unidades quer adicionar?'))
        qtdProdutos.append(qtd)
        continue
    elif valor == 2:
        produto = input('Produto: ')
        if produto not in produtos:
            print('O produto não está no estoque para ser removido.')
            continue
        else:
            for k in range(len(produtos)):
                if produtos[k] == produto:
                    produtos.remove(produto)
                    qtdProdutos.remove(qtdProdutos[k])
    elif valor == 3:
        if len(produtos) == 0:
            print('Não existem produtos no estoque.')
        else:
            for j in range(len(produtos)):
                print(f'{produtos[j]} - {qtdProdutos[j]}')
            continue
    elif valor == 4:
        break
