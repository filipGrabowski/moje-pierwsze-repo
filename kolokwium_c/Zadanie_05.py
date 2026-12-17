n = int(input())
while (n<0):
    print("podaj liczbę dodatnią")
    n = int(input())

wyniki = []

for i in range(n):
    wynik = int(input())
    while wynik > 100 or wynik < 0:
        print("Niepoprawny wynik")
        wynik = int(input())
    wyniki.append(wynik)

p = int(input())
while p > 100 or p < 0:
    print("podaj poprawny próg")
    p = int(input())

zal_s = 0
zal_am = 0
zal_l = []

for procent in wyniki:
    if procent >= p:
        zal_s = zal_s + procent
        zal_l.append(procent) 
        zal_am = zal_am + 1

print(f"wyniki zdające: {zal_l}")
print(f"przekroczyło próg: {zal_am}")
print(f"suma wyników: {zal_s}")
    