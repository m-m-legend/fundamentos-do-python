def utiDic():
    estudantes = {}
    while True:  
        print("1 - Adicionar | 2 - Remover | 3 - Atualizar | 4 - Sair")
        des = int(input("O que deseja fazer? "))
        if des == 1:
            q = "sim"
            while q == "sim":
                nome = input("Qual o nome do estudante? ")
                idade = int(input("Qual sua idade? "))
                nota = float(input("Qual sua nota? "))
                final = {'idade': idade, 'nota': nota} 
                estudantes[nome] = final
                print(estudantes)
                q = input("Continua? ")
                if q == "não":
                    break
        elif des == 2:
            retirar = input("Quem deseja retirar? ")
            if retirar in estudantes: 
                del estudantes[retirar]  
                print(estudantes, "Estudante removido com sucesso.")
            else:
                print("Esse estudante não está cadastrado.")
        elif des == 3:
            atual = input("Quem deseja atualizar? ")
            if atual in estudantes:
                idadeN = int(input("Qual a idade nova? "))
                notaN = float(input("Qual a nota nova? "))
                estudantes[atual] = {'idade': idadeN, 'nota': notaN}
                print(estudantes)
        elif des == 4:
            print("Saindo...")
            break  
        else:
            print("Opção inválida.")

utiDic()

