arr = list(map(int, input("Massiv elementlarini kiriting: ").split()))

toqlar = []
for x in arr:
    if x % 2 != 0:
        toqlar.append(x)

print("Toqlar:", *toqlar)
print("Toqlar soni =", len(toqlar))