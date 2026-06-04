arr = list(map(int, input("Massiv elementlarini kiriting (toq dona): ").split()))

# 1-indeksdan boshlab oxirigacha har 2-elementni olamiz (toq indekslar: 1, 3, 5...)
# Keyin uni [::-1] orqali teskari qilamiz
natija = arr[1::2][::-1]

print("Natija:", *natija)