# Mengambil input dari user
# Input dikonversi ke tipe data float agar bisa menerima angka desimal
celsius = float(input("Masukkan suhu dalam Celsius: "))

# Mengimplementasikan rumus matematika: F = (C * 9/5) + 32
# Menggunakan operator perkalian (*), pembagian (/), dan penjumlahan (+)
fahrenheit = (celsius * 9/5) + 32

# Menampilkan hasil perhitungan ke layar
print(f"{celsius} derajat Celsius sama dengan {fahrenheit} derajat Fahrenheit.")
