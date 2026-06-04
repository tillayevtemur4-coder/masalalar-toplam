arr = list(map(int, input("Massiv elementlarini kiriting: ").split()))

juft_indekslar = arr[::2]   # 0, 2, 4...
toq_indekslar = arr[1::2]   # 1, 3, 5...

natija = juft_indekslar + toq_indekslar
print("Natija:", *natija)