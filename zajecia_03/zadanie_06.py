s = int()
v = int()
n = int(input("podaj liczbę "))
s = n
while n != 0:
    n = int(input("podaj liczbę "))
    s = s + n
    v = v + 1
print(f"suma: {s}")
print(f"liczba wartosci: {v}")