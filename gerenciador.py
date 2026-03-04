import time
import csv

print('Olá, eu sou seu gerenciador e irei lhe ajudar com suas finanças.' \
'Para começarmos...')

V1 = int(input("Digite qual sua renda fixa?"))

V2 = int(input("Você possui alguma outra renda? se sim digite o valor, pra não digite (0):"))

total = V1 + V2
print("Certo então sua renda total é de:{}".format(total))

#despesas
D1 = int(input("você paga aluguel? se sim digite o (valor), pra não digite (0):"))

print("certo, agora vamos partir para as contas fixas da casa, para prosseguir informe o")
D2 = int(input("Valor da sua conta de água:"))

D3 = int(input("agora informe o valor da sua Luz:"))

D4 = int(input("quanto de internet você paga?"))

D5 = int(input("informe o valor que gasta com lazer, ex plataformas de stream, ifood, etc:"))

print("Aguarde enquanto processamos as informações...")
time.sleep (5)

#calculo das despesas
despesas = D1 + D2 + D3 + D4 + D5

print ("o valor total de suas despesas é de:\033[31m{}\033[0m".format(despesas))

valorp = total - despesas
print("com isso você fica no positivo esse mês de:\033[32m{}\033[0m".format(valorp))

if valorp > 0:
    print("\033[32m Esse mês fechou no lucro em!!\033[0m")

elif valorp == 0:
    print ("esse mês fechamos no 0 a 0")

else:
 print("\033[31mm esse mês você ficou no prejuízo...\033[0m")

with open("financas.csv", mode="a", newline="", encoding="utf-8") as arquivo:
    writer = csv.writer(arquivo)

    writer.writerow(["Renda Fixa", "Renda Extra", "Total Renda",
                     "Aluguel", "Água", "Luz", "Internet", "Lazer",
                     "Total Despesas", "Saldo Final"])

    writer.writerow([V1, V2, total,
                     D1, D2, D3, D4, D5,
                     despesas, valorp])

print("Dados salvos na planilha financas.csv com sucesso!")