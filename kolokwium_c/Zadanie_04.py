n = int(input())
lista = []
for i in range(n):
    lista.append(int(input()))


max = lista[0]
idx = 0
c = -1


for liczba in lista:
    c = c+1
    if (liczba >= max):
        max = liczba
        idx = c

print(f"największa: {max}")
print(f"Indeks: {idx}")