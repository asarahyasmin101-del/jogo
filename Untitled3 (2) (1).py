import time
for i in range (3): 
    time.sleep(1)
    print("carregando...")

print("-" *50)
print("                PERSONAGEM")
print("-" * 50)
print ()
print("para comecar faça seu personagem")
home=input("qual seu nome? ")

print()

classe=input("classe ")
print()

while classe != "mago" and classe != "guerreiro":
    classe = input("Escolha sua classe (mago ou guerreiro): ").lower()
    
    if classe != "mago" and classe != "guerreiro":
        print("Opção inválida! Tente novamente.")

print("Você escolheu:", classe)

print("ola "+home+"!!!" " voce sera um " +classe+ " incrivel ")
print()

print("=" * 50)
print()

print("-" * 50)
print("                        NIVEIS DE PODERES")
print("-" * 50)
print ()

print("aora e seu nivel")

nivel = int(input("Digite seu nível: "))


if nivel < 1 or nivel > 100:
    print("Valor inválido! Definindo nível como 1.")
    nivel = 1

print("Nível final:", nivel)

hp=nivel*50

print("pelo nivel que você está, seu hp sera" , hp)
print ()

mana=nivel* 30

print("de acordo com seu nivel,sua mana é" , mana)
print()

print("-" * 50)
print("              COMPRAS")
print("-" * 50)
print()
print("vamos as compras")

ouro =100.100

compra = int(input("quantas armas você deseja comprar?:"))
if compra<= 0:
    print("voce nao pode colocar 0 entao voce tera 1 arma")
else:
    print("voce comprou armas o sufuciente pode ir pra proxima fase")
print()


arma = 12.30

soma = compra * arma

gasto = ouro - soma

if ouro < gasto:
    ouro - gasto
    print("Compra realizada!")
    print("Ouro restante:", ouro)
else:
    print("Saldo insuficiente! Venda recusada.")
    compra = 0

print("voce comprou:" , compra , "armas,e seu troco é:" , round (gasto, 2))



 



print("Um monstro apareceu!")
print("1 - Atacar")
print("2 - Magia")
print("3 - Fugir")

acao = int(input("Escolha sua ação: "))
mana = int(input(" Qual sua mana? "))



vida_monstro = 30

while vida_monstro > 0:
    acao = input("Digite 'atacar' ou 'fugir': ")

    if acao == "fugir":
        print("Você fugiu da batalha!")
        break
    elif acao == "atacar":
        dano = 10
        vida_monstro -= dano
        print(f"Você causou {dano} de dano!")
        print(f"Vida restante do monstro: {vida_monstro}")

    else:
        print("Ação inválida!")

if vida_monstro <= 0:
    print("Monstro derrotado!")




if acao == 1:
    print("Você atacou o monstro! ")
    
elif acao == 2:
    print()
    if mana == 20:
        print("Você lançou magia!")
        mana - 20
    else:
        print("Mana insuficiente!")

elif acao == 3:
    print ("voce fugiu!")



else:
    print("Ação inválida!")
  


bomba = 10

while bomba > 0:
    bomba = bomba - 1
    print(f"o contador está em {bomba}")
print("a bomba explodiu")

print("=" * 50)