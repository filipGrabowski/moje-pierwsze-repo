def ocena(punkty):
    if punkty < 50:
        return 2
    if punkty < 70:
        return 3
    if punkty < 90:
        return 4
    return 5

pkt=[]
imie=[]

for i in range (3):
    imie.append(str(input()))
    pkt.append(int(input()))
    while (pkt[i] <0 or pkt[i] > 100):
        print("podaj poprawną ilość punktów")
        pkt.append(int(input()))
for r in range (3):
    print(f"{imie[r]}: {ocena(punkty=pkt[r])}")
