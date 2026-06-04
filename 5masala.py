n = int(input("n ni kiriting (n <= 10): "))

F = []
if n >= 1:
    F.append(1)
if n >= 2:
    F.append(1)

for i in range(2, n):
    keyingi_had = F[i - 1] + F[i - 2]
    F.append(keyingi_had)

print("Massiv elementlari:", F)