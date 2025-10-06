# Program untuk mencari bilangan terbesar dari tiga angka

# Input tiga bilangan dari pengguna
a = int(input("Masukkan angka pertama: "))
b = int(input("Masukkan angka kedua: "))
c = int(input("Masukkan angka ketiga: "))

# Proses perbandingan
if a >= b and a >= c:
    print("Angka terbesar adalah:", a)
elif b >= a and b >= c:
    print("Angka terbesar adalah:", b)
else:
    print("Angka terbesar adalah:", c)
