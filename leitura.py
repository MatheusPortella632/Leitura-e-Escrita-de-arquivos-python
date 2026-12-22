with open("teste.txt","w") as arquivo:
    arquivo.write("Python é uma linguagem poderosa.\n")
    arquivo.write("Estamos aprendendo arquivos.")

with open("teste.txt","r") as arquivo:
    conteudo=arquivo.read()
print(conteudo)

with open("teste.txt","a") as arquivo:
    arquivo.write("\nNovo registro adicionado.")

with open("teste.txt","r") as arquivo:
    for linha in arquivo:
        print(linha.strip())




