n = int(input("podaj ile wierszy: "))
d = 1
if n < 0:
    print("podaj liczbę >0")
elif n == 0:
    pass
else:
    print("python 0")
    for i in range(n-1):
        print(f"python {2 ** (d)}")
        d = d + 1