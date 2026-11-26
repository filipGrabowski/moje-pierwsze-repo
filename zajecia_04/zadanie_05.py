lista = []

n = int(input())
while n < 0:
    n = input()

for i in range(n):
    lista.append(int(input()))

max = lista[0]
for cyferek in lista:
    if cyferek > max:
        max = cyferek
print(f"max: {max}")
