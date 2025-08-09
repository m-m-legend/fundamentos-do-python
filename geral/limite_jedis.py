aux = "s"
nomes = []
habilidades = []
ordens = []
while aux == "s":
    nome = input("Insira o nome do personagem: ")
    nomes.append(nome)
    habilidade = int(input("Insira o nível de habilidade: "))
    habilidades.append(habilidade)
    ordem = input("Insira a ordem do seu personagem (Jedi ou Sith): ")
    ordens.append(ordem)
    aux = input("Continua?")
limite = int(input("Qual seu limite?"))
print(nomes)
print(ordens)
print(habilidades)
jedis = []
for i in range(len(ordens)):
    if ordens[i] == 'jedi' and habilidades[i]>limite:
        jedis.append(nomes[i])
print(jedis)