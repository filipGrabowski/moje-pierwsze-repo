n = int(input())
while (n<0):
    print("podaj liczbę nieujemną")
    n = int(input())

s = 0

for i in range(n):
    if i % 4 == 0:
        s = s + i
print(s)