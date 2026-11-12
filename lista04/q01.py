print("UFC - Programação")
print("Nome: Nágylla Abreu")
n = int(input("Insira um valor para N: "))
print("Sequência de Fibonacci: ")
fibo = [0, 1]
a = 0
b = 1
c = 0
while b<=n:
  print(*fibo)
  c = a + b
  a = b
  b = c
  fibo.append(b)
