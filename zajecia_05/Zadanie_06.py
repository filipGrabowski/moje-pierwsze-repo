def suma_liczb(liczby):
    suma = 0
    for liczba in liczby:
        suma = liczby[liczba] + suma
    return suma

liczby=[]
n = int(input())
while (n < 0):
    print("podaj poprawną ")
    n = int(input())

for  i in range(n):
    liczby.append(int(input()))





print (suma_liczb)