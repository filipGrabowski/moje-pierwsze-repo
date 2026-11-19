n = int(input())
while n <= 0:
    print("należy podać liczbę dodatnią, spróbuj ponownie")
    n = int(input())
s = int()
for i in range(1, n+1):
    s = s+i
    
print(s)