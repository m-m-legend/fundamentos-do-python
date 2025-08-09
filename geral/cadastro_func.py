def adic_func(funcionarios):
    q = 'sim'
    while q == 'sim':
        ID = int(input("ID: "))
        nome = input("Nome: ")
        cargo = input("Cargo: ")
        final = {'ID': ID, 'Cargo': cargo}
        funcionarios[nome] = final
        q = input("Continua? ")
        if q != 'sim':
            break
def remove_func(funcionarios):
    remover = input('Quem deseja remover? ')
    if remover in funcionarios:
        del funcionarios[remover]
        print(funcionarios, 'Removido com sucesso.')
    else:
        print('Funcionário não existente.')

def atual_func(funcionarios):
    atual = input('Quem deseja atualizar? ')
    print('6 - atualizar ID | 7 - atualizar cargo | 8 - atualizar ID e cargo')
    r = int(input("O que deseja atualizar? "))
    
    if atual not in funcionarios:
        print("Funcionário não encontrado.")
        return
    
    if r == 6:
        IDnovo = int(input("Novo ID: "))
        funcionarios[atual]['ID'] = IDnovo
        print("ID atualizado com sucesso.")
    
    elif r == 7:
        cargoNovo = input('Novo cargo: ')
        funcionarios[atual]['Cargo'] = cargoNovo
        print("Cargo atualizado com sucesso.")
    
    elif r == 8:
        IDnovo = int(input("Novo ID: "))
        cargoNovo = input('Novo cargo: ')
        funcionarios[atual]['ID'] = IDnovo
        funcionarios[atual]['Cargo'] = cargoNovo
        print("ID e cargo atualizados com sucesso.")
    
    else:
        print("Opção inválida.")

def busca_info(funcionarios):
    print('9 - buscar ID | 10 - buscar cargo')
    t = int(input('O que deseja buscar? '))
    
    if t == 9:
        buscaID = int(input('Qual o ID buscado? '))
        encontrado = False
        for nome, info in funcionarios.items():
            if info['ID'] == buscaID:
                print(f'O ID {buscaID} pertence ao funcionário(a) {nome}.')
                encontrado = True
                break
        if not encontrado:
            print("Nenhum funcionário encontrado com esse ID.")
    
    elif t == 10:
        buscaCargo = input('Qual o cargo buscado? ')
        encontrados = []
        for nome, info in funcionarios.items():
            if info['Cargo'] == buscaCargo:
                encontrados.append(nome)
        if encontrados:
            print(f'Funcionários com cargo {buscaCargo}: {", ".join(encontrados)}')
        else:
            print(f'Nenhum funcionário encontrado com o cargo {buscaCargo}.')


def main():
    print("MENU DE CADASTRO")
    funcionarios = {}
    while True:
        print("1 - Adicionar | 2 - Remover | 3 - Atualizar | 4 - Busca | 5 - Sair")
        des = int(input("Ação: "))
        if des == 1:
            adic_func(funcionarios)
            print(funcionarios)
        elif des == 2:
            remove_func(funcionarios)
        elif des == 3:
            atual_func(funcionarios)
            print(funcionarios)
        elif des == 4:
            busca_info(funcionarios)
            print(funcionarios)
        elif des == 5:
            print('Saindo...')
            break
        else:
            print('Opção inválida.')

if __name__ == "__main__":
    main()



