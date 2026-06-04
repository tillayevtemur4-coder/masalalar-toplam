arr = list(map(int, input("Massiv elementlarini kiriting: ").split()))

juftlar = [x for x in arr if x % 2 == 0]
toqlar = [x for x in arr if x % 2 != 0]

# Toqlarni teskari tartibga o'giramiz
toqlar_teskari = toqlar[::-1]

natija = juftlar + toqlar_teskari
print("Natija:", *natija)