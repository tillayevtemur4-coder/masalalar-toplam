arr = list(map(int, input("Massiv elementlarini kiriting: ").split()))

juftlar = []
for x in arr:
    if x % 2 == 0:
        juftlar.append(x)

# Juftlarni teskari tartibda chiqaramiz
juftlar_teskari = juftlar[::-1]
print("Juftlar (teskari):", *juftlar_teskari)
print("Juftlar soni =", len(juftlar))