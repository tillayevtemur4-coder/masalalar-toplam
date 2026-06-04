n = int(input("n ni kiriting (n > 2): "))
A = int(input("A ni kiriting: "))
B = int(input("B ni kiriting: "))

arr = [A, B]
yigindi = A + B  # Dastlabki ikkita element yig'indisi

for i in range(2, n):
    arr.append(yigindi)
    yigindi += arr[-1]  # Yangi qo'shilgan elementni yig'indiga qo'shamiz

print("Natija:", arr)