n = int(input())
while (n<0):
    print("podaj liczbę nieujemną")
    n = int(input())

if (n <= 20):
    print("wystarczy miejsc")
else:
    print("za mało miejsc")
    print(f"brakuje miejsc: {n-20}")