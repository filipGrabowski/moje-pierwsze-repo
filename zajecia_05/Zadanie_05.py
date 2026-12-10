def czy_parzysta(liczba):
    if (liczba %2 == 0 or liczba == 0):
        return True
    else:
        return False

liczba = int(input())

if czy_parzysta == True:
    print("Parzysta")
else:
    print("Nieparzysta")