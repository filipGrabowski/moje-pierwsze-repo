n = int(input())
while n <= 0:
    print("należy podać liczbę dodatnią, spróbuj ponownie")
    n = int(input())
for i in range(n+1):
    if i % 2 == 0 and i != 0:
        print(i)