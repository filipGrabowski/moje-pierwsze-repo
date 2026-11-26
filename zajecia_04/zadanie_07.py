lista = []

n = int(input())
while n < 0:
    n = input()

for i in range(n):
    lista.append(int(input()))

szuk = int(input())
indeksy = []
for i in lista:
    if lista[i] == szuk:
        append.indeksy()
    else:
        print("nie znaleziono")