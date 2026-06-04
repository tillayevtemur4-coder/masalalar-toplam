n = int(input("n ni kiriting (n <= 10): "))

A = []
power = 1  # 2 ning 0-darajasi 1 ga teng

for i in range(n):
    A.append(power)
    power *= 2

print("Massiv elementlari:", A)