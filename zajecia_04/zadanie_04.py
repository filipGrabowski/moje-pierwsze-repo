lista = []

n = int(input())
while n < 0:
    n = input()

for i in range(n):
    lista.append(int(input()))

lista2 = []

for cyferka in lista:
    if cyferka >= 0:
        lista2.append(cyferka)

print (lista2)
print(f"dodatnie: {len(lista2)}")