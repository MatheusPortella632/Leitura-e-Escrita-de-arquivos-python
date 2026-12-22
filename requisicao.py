import json
import requests

url="https://api.agify.io/?name=Matheus"

resposta = requests.get(url)
print(resposta.status_code)
print(resposta.text)

dados=resposta.json()


print("Nome: ",dados["name"])
print("Idade Estimada: ",dados["age"])
print("Número de registros: ",dados["count"])


with open("dados_api.json","w") as arquivo:
    json.dump(dados,arquivo)