# Program untuk mencetak deret Fibonacci sampai n bilangan

n = int(input("Masukkan jumlah bilangan Fibonacci: "))

# Bilangan pertama dan kedua
a, b = 0, 1

print("Deret Fibonacci:")
for i in range(n):
    print(a)
    a, b = b, a + b
