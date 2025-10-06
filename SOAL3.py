# Program Fibonacci sampai nilai maksimum N
n = int(input("Masukkan nilai maksimum Fibonacci: "))

a, b = 0, 1

print("Deret Fibonacci hingga", n, ":")
while a <= n:
    print(a)
    a, b = b, a + b
