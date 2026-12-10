o2 = 49
o3 = 69
o4 = 89
o5 = 100
ocena1 = 2
ocena2 = 2
ocena3 = 2

imie1 = input()
punkty1 = int(input())
while (punkty1 <0 or punkty1 > 100):
    print("podaj poprawną ilość punktów")
    punkty1 = int(input())

imie2 = input()
punkty2 = int(input())
while (punkty2 <0 or punkty2 > 100):
    print("podaj poprawną ilość punktów")
    punkty2 = int(input())

imie3 = input()
punkty3 = int(input())
while (punkty3 <0 or punkty3 > 100):
    print("podaj poprawną ilość punktów")
    punkty3 = int(input())


if punkty1 <=o2:
    ocena1 = 2
else:
    if punkty1 <=o3:
        ocena1 = 3
    else:
        if punkty1 <=o4:
            ocena1 = 4
        else:
            if punkty1 <=o5:
                ocena1 = 5

if punkty2 <=o2:
    ocena1 = 2
else:
    if punkty2 <=o3:
         ocena2 = 3
    else:
        if punkty2 <=o4:
            ocena1 = 4
        else:
            if punkty2 <=o5:
                ocena1 = 5

if punkty3 <=o2:
    ocena1 = 2
else:
    if punkty3 <=o3:
        ocena1 = 3
    else:
        if punkty3 <=o4:
            ocena1 = 4
        else:
            if punkty3 <=o5:
                ocena1 = 5

print(f"{imie1}: {ocena1}")
print(f"{imie2}: {ocena2}")
print(f"{imie3}: {ocena3}")