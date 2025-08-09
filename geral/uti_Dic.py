'''Crie um dicionário que armazene informações sobre estudantes, onde a chave é o nome do estudante e o valor é outro dicionário contendo idade e notas. Escreva funções p/ adicionar um novo estudante, remover um estudante e atualizar informações de um estudante.'''
def adicionar_estudante(estudantes):
    while True:
        nome = input("Qual o nome do estudante? ")
        idade = int(input("Qual sua idade? "))
        nota = float(input("Qual sua nota? "))
        final = {'idade': idade, 'nota': nota} 
        estudantes[nome] = final
        print(estudantes)
        q = input("Continua? ")
        if q.lower() != "sim":
            break

def remover_estudante(estudantes):
    retirar = input("Quem deseja retirar? ")
    if retirar in estudantes: 
        del estudantes[retirar]  
        print(estudantes, "Estudante removido com sucesso.")
    else:
        print("Esse estudante não está cadastrado.")

def atualizar_estudante(estudantes):
    atual = input("Quem deseja atualizar? ")
    if atual in estudantes:
        idadeN = int(input("Qual a idade nova? "))
        notaN = float(input("Qual a nota nova? "))
        estudantes[atual] = {'idade': idadeN, 'nota': notaN}
        print(estudantes)

def main():
    estudantes = {}
    while True:  
        print("1 - Adicionar | 2 - Remover | 3 - Atualizar | 4 - Sair")
        des = int(input("O que deseja fazer? "))
        if des == 1:
            adicionar_estudante(estudantes)
        elif des == 2:
            remover_estudante(estudantes)
        elif des == 3:
            atualizar_estudante(estudantes)
        elif des == 4:
            print("Saindo...")
            break  
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    main()
