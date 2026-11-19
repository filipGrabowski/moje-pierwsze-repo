n = int(input())
while n <= 0:
    print("należy podać liczbę dodatnią, spróbuj ponownie")
    n = int(input())
for i in range(1, n+1):
    print("#"*i)