n = int(input("n ni kiriting (n <= 10): "))

A = []
current = 1

for i in range(n):
    A.append(current)
    current += 2

print("Massiv elementlari:", A)