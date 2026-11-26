lista = []

n = int(input())
while n <= 0:
    n = input()

a = int()

for i in range(n):
    lista.append(int(input()))
for liczba in lista:
    a = liczba + a
print(f"Suma: {a}")


print(f"średnia: {a/n}")
