# Program menghitung Luas Segitiga
# Menggunakan operator aritmatika *, /, dan assignment =

# Input data dari user
alas = float(input("Masukkan alas: "))
tinggi = float(input("Masukkan tinggi: "))

# Proses hitung (Operator: * untuk kali, / untuk bagi)
# Prioritas: Perkalian dan pembagian dilakukan dari kiri ke kanan
luas = (alas * tinggi) / 2

# Output hasil
print("Luas segitiga adalah:", luas)
