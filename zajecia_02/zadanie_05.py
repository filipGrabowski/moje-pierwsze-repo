pkt = int(input("Ile masz punktów: "))

if pkt >= 10:
    print("zaliczone")
else:
    print("niezaliczone")
    print(f"brakuje punktów: {10-pkt}")