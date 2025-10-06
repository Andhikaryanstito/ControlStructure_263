# Program untuk mencetak pola angka bertingkat

n = int(input("Masukkan nilai n: "))

for i in range(1, n + 1):        # loop baris
    for j in range(i):           # loop isi tiap baris
        print(i, end=" ")
    print()                      # pindah baris
