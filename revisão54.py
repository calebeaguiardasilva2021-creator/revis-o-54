# Leia 10 números inteiros e armazene-os em uma lista.
# Mostre a soma dos pares e a soma dos ímpares separadamente.
# Exemplo: [2, 3, 4, 5] → pares = 6, ímpares = 8.
# Inicializa a lista
numeros = []

# Lê 10 números inteiros
for i in range(10):
    n = int(input(f"Digite o {i+1}º número inteiro: "))
    numeros.append(n)

# Calcula as somas
soma_pares = sum([x for x in numeros if x % 2 == 0])
soma_impares = sum([x for x in numeros if x % 2 != 0])

# Mostra os resultados
print("Lista:", numeros)
print("Soma dos pares =", soma_pares)
print("Soma dos ímpares =", soma_impares)
