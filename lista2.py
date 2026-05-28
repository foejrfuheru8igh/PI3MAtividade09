```python id="hf8wqp"
# ATIVIDADE - LAÇO DE REPETIÇÃO WHILE

# Questão 1

print("\nQUESTÃO 1")

n = int(input("Digite um número positivo: "))

contador = 1

while contador <= n:
    print(contador, end=" ")
    contador += 1

print()


# Questão 2

print("\nQUESTÃO 2")

n = int(input("Digite um número: "))

contador = 1
soma = 0

while contador <= n:
    soma += contador
    contador += 1

print("Soma =", soma)


# Questão 3

print("\nQUESTÃO 3")

numero = int(input("Digite um número: "))

contador = 1

while contador <= 10:
    print(numero, "x", contador, "=", numero * contador)
    contador += 1


# Questão 4

print("\nQUESTÃO 4")

idade = int(input("Digite sua idade: "))

while idade < 0 or idade > 150:
    print("Idade inválida!")
    idade = int(input("Digite novamente: "))

print("Idade válida:", idade)


# Questão 5

print("\nQUESTÃO 5")

soma = 0

numero = int(input("Digite um número (0 para parar): "))

while numero != 0:
    soma += numero
    numero = int(input("Digite outro número (0 para parar): "))

print("Soma total =", soma)


# Questão 6

print("\nQUESTÃO 6")

horas = int(input("Quantas horas serão registradas? "))

contador = 1
total = 0

while contador <= horas:
    producao = int(input(f"Produção da hora {contador}: "))
    total += producao
    contador += 1

media = total / horas

print("Produção total =", total)
print("Produção média =", media)


# Questão 7

print("\nQUESTÃO 7")

n = int(input("Digite um número: "))

while n > 0:
    print(n, end=" ")
    n -= 1

print("Lançamento!")


# Questão 8

print("\nQUESTÃO 8")

inicio = int(input("Digite o início: "))
fim = int(input("Digite o fim: "))

while inicio <= fim:
    if inicio % 2 == 0:
        print(inicio, end=" ")
    inicio += 1

print()


# Questão 9

print("\nQUESTÃO 9")

opcao = 0

while opcao != 3:

    print("\n1 - Somar")
    print("2 - Subtrair")
    print("3 - Sair")

    opcao = int(input("Escolha uma opção: "))

    if opcao == 1:
        a = float(input("Digite o primeiro número: "))
        b = float(input("Digite o segundo número: "))
        print("Resultado =", a + b)

    elif opcao == 2:
        a = float(input("Digite o primeiro número: "))
        b = float(input("Digite o segundo número: "))
        print("Resultado =", a - b)

    elif opcao == 3:
        print("Programa encerrado.")

    else:
        print("Opção inválida!")


# Questão 10

print("\nQUESTÃO 10")

orcamento = float(input("Digite o orçamento máximo: "))

total_gasto = 0

gasto = float(input("Digite um gasto (negativo para sair): "))

while gasto >= 0 and total_gasto + gasto <= orcamento:
    total_gasto += gasto
    gasto = float(input("Digite outro gasto: "))

print("Total gasto =", total_gasto)
print("Saldo restante =", orcamento - total_gasto)

if total_gasto > orcamento:
    print("Orçamento excedido!")
```
