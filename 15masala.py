arr = list(map(int, input("Massiv elementlarini kiriting (juft dona): ").split()))

toq_indekslar = arr[1::2]       # 1, 3, 5... (o'sish tartibida joylashgan)
juft_indekslar_teskari = arr[::2][::-1]  # 0, 2, 4... ning teskarisi

natija = toq_indekslar + juft_indekslar_teskari
print("Natija:", *natija)