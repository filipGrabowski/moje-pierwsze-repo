wyniki = []
n = int(input())
while n < 0:
    n = input()

for i in range(n):
    a = int(input())
    while a > 100 or a < 0:
        print("Niepoprawny wynik")
        a = int(input())
    wyniki.append(a)
    

s = int()
for liczba in wyniki:
    s = liczba + s

zal = []

for wynik in wyniki:
    if wynik >= 50:
        zal.append(wynik)


print(f"wyniki: {wyniki}")
print(f"średnia: {s/n}")
print(f"liczba zaliczeń: {len(zal)}")
