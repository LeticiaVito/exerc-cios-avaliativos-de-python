#Criar um programa que pergunto ao usuário o nome que ele está procurando, verifique se onome consta de uma lista e retorne para o usuário se o nome consta da lista ou não, usar obreak.
nomes = ["Letica", "Bruna", "Carol", "Duda", "Eduarda"]
nome_procurado = input("Digite o nome que você está procurando: ")
for nome in nomes:
    if nome.lower() == nome_procurado.lower():
        print(f"O nome {nome_procurado} foi encontrado na lista!")
        break
else:
    print(f"O nome {nome_procurado} não foi encontrado na lista.")
    