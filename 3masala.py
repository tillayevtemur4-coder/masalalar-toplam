n = int(input("n ni kiriting: "))
A_first = float(input("A (boshlang'ich had) ni kiriting: "))
D = float(input("D (ayirma) ni kiriting: "))

massiv = [0] * n
massiv[0] = A_first

for i in range(1, n):
    massiv[i] = massiv[i - 1] + D

print("Massiv elementlari:", massiv)