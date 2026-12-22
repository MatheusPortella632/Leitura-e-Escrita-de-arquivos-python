import csv

dados = [
    ["nome", "idade", "cidade"],
    ["Ana",25,"São Paulo"],
    ["Carlos",30,"Rio de janeiro"],
    ["Maria",28,"Belo Horizonte"]
]

with open("pessoas.csv","w",newline="") as arquivo:
    writer=csv.writer(arquivo)
    writer.writerows(dados)

with open("pessoas.csv","r") as arquivo:
    leitor=csv.reader(arquivo)
    for linha in leitor:
        print(linha)