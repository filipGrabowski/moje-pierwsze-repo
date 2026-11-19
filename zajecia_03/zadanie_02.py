n = int(input())
while n < 0:
    print("podano liczbę ujemną, spróbuj ponownie")
    n = int(input())
while n >= 0:
    print(n)
    n = n - 1
print("start!")