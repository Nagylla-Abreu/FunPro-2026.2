lista = []
valores = []
media = 0
qtdmediacima = 0
lim = int(input("Digite o valor de Limite: "))
N = int(input("Digite o número de elementos do conjunto: "))

for i in range(N):
    lista.append([0])

for i in range(N):
    lista[i] = int(input(f"Digite o elemento {i} do conjunto: "))
    media += lista[i]
media = media / N

for i in range(N):
    if lim > lista[i] >= media:
        qtdmediacima += 1
        valores.append(lista[i])

print("UFC - Programação")
print("Valores da lista: ")
print(*lista)
print(f"Média = {media:.2f}")
print(f"Limite = {lim}")
print(f"Quantidade de elementos maiores ou iguais a média e menores que o limite = {qtdmediacima}")
print(f"Elemetos maiores ou iguas a média e menores que o limite = {valores}")
