from random import randint

lista = []
total = 0

while total < 1 or total > 1000:
    total = int(input("Insira o total de elementos que sua lista terá: "))

for i in range(total):
    lista.append([0])
    
for i in range(total):
    lista[i] = randint(1, 2000)
    
print("UFC - Programação")
print("Nome: Nágylla Abreu")
print("Vetor - Ordem Original: ")

for i, j in enumerate(lista):
    print(f"Posição {i} - Valor {j}")
    
for i in range(total):
    for j in range(i+1, total):
        if lista[i] > lista[j]:
            item = lista[i]
            lista[i] = lista[j]
            lista[j] = item

print("Vetor - Ordenado")
for i, j in enumerate(lista):
    print(f"Posição {i} - Valor {j}")
