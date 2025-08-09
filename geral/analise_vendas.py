def adicionar_venda(vendas, produto, quantidade):
    if produto in vendas:
        vendas[produto] += quantidade
    else:
        vendas[produto] = quantidade

def remover_produto(vendas, produto):
    if produto in vendas:
        del vendas[produto]
    else:
        print("O produto não existe nas vendas.")

def atualizar_quantidade_vendida(vendas, produto, nova_quantidade):
    if produto in vendas:
        vendas[produto] = nova_quantidade
    else:
        print("O produto não existe nas vendas.")

def calcular_total_vendido(vendas):
    total = sum(vendas.values())
    return total

# Exemplo de uso:
vendas = {}

# Adicionar vendas
adicionar_venda(vendas, "Produto A", 10)
adicionar_venda(vendas, "Produto B", 5)
adicionar_venda(vendas, "Produto A", 7)  # Adicionando mais vendas do Produto A

# Mostrar vendas
print("Vendas:", vendas)

# Remover produto
remover_produto(vendas, "Produto B")

# Mostrar vendas após remoção
print("Vendas após remover o Produto B:", vendas)

# Atualizar quantidade vendida
atualizar_quantidade_vendida(vendas, "Produto A", 20)

# Mostrar vendas após atualização
print("Vendas após atualizar quantidade do Produto A:", vendas)

# Calcular total de produtos vendidos
total_vendido = calcular_total_vendido(vendas)
print("Total de produtos vendidos:", total_vendido)
