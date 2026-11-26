lista = []
n = int(-1)
while n < 0:
    n = int(input())

if n == 0:
    pass
else:

    for i in range(n):
        lista.append(input())
    print(lista)

    for i in range(n):
        print (lista[i])