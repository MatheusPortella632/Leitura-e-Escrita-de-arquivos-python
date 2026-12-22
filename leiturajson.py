import json

dados = {
    "nome": "Ana",
    "idade":25,
    "cidade":"São paulo"

}

with open("usuario.json","w") as arquivo:
    json.dump(dados,arquivo)


with open("usuario.json","r") as arquivo:
    dados = json.load(arquivo)
print(dados)




