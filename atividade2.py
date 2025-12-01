#Criar um programa que pergunte ao usuário quantos números ele quer somar. O programa deve então pedir esses números e somá-los. Vamos usar um for.
quantidade = int(input("Quantos números você quer somar? "))
soma = 0
for i in range(quantidade):
    numero = float(input(f"Digite o número {i+1}: "))
    soma += numero
print(f"A soma dos {quantidade} números é: {soma}")