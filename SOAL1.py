# Program untuk mengevaluasi performa siswa berdasarkan rata-rata dari 5 nilai

print("=== Program Evaluasi Kinerja Siswa ===")

# Input 5 nilai siswa
n1 = float(input("Masukkan nilai ke-1: "))
n2 = float(input("Masukkan nilai ke-2: "))
n3 = float(input("Masukkan nilai ke-3: "))
n4 = float(input("Masukkan nilai ke-4: "))
n5 = float(input("Masukkan nilai ke-5: "))

# Hitung rata-rata
average = (n1 + n2 + n3 + n4 + n5) / 5

# Tampilkan hasil rata-rata
print("\nRata-rata nilai kamu adalah:", average)

# Evaluasi performa berdasarkan rata-rata
if average >= 90:
    print("Excellent performance 🏆")
elif average >= 80:
    print("Very Good performance 💪")
elif average >= 70:
    print("Good performance 🙂")
elif average >= 60:
    print("Average performance 😐")
else:
    print("Need Improvement 😔")

print("\n=== Program Selesai ===")
