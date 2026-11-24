matriz = []
print('UFC - Programação - 24/11/26')
print('Nome: Nágylla Abreu\n')

M = int(input('Digite o valor de M para setar a ordem da matriz: '))
somaprin = 0
somasec = 0

for i in range(0, M):
    matriz.append([0]*M)

for i in range (0, M):
    for j in range(0, M):
        matriz[i][j] = int(input(f'Insira um valor para {i, j}: '))
        if i==j:
            somaprin += matriz[i][j]
        if i+j==(M-1):
            somasec += matriz[i][j]

print('Matriz:')

for i in range(0, M):
    print(*matriz[i])
    
print(f'\nSomatório Diagonal Principal = {somaprin}')
print(f'Somatório Diagonal Secundária = {somasec}')
