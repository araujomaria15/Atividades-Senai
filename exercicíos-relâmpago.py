#par ou ímpar
numero = int(input("Digite um número inteiro: "))

if numero % 2 == 0:
    print("O número é par")
else:
    print("O número é ímpar")

#múltiplos de 3
for numero in range(1, 51):
    if numero % 3 == 0:
        print(numero)

#média de notas
n1 = float(input("Primeira nota: "))
n2 = float(input("Segunda nota: "))
n3 = float(input("Terceira nota: "))
n4 = float(input("Quarta nota: "))

media = (n1 + n2 + n3 + n4 ) / 4

if media >= 7:
    print("Aprovado")
elif media >= 5:
    print("Recuperação")
else:
    print("Reprovado")