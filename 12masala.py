arr = list(map(int, input("Massiv elementlarini kiriting (juft dona): ").split()))

# Slicing [::2] har 2-elementni (ya'ni 0, 2, 4...) if-siz ajratib oladi
natija = arr[::2]

print("Natija:", *natija)