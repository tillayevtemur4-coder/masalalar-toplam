# Kiritish: birinchi qatorda n va K, ikkinchi qatorda massiv elementlari
n, K = map(int, input("n va K ni kiriting: ").split())
arr = list(map(int, input(f"{n} ta element kiriting: ").split()))

# range(K, n, K) orqali faqat K ga karrali indekslarni if-baho`siz bosib o'tamiz
natija = [arr[i] for i in range(K, len(arr), K)]

print("Natija:", *natija)