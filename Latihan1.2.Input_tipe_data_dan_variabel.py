barang = "ikan"
berat = 100
lebar = 6.5
hidup = True
print(type(barang))  #ini mengggunakan tipe data yaitu string
print(type(berat))  #ini mengggunakan tipe data yaitu interjer
print(type(lebar)) #ini mengggunakan tipe data yaitu floating
print(type(hidup)) #ini mengggunakan tipe data yaitu boolean

#baris atas berisi variable  input data yang berfungsi sebagai inputan dari sebuah data yang ingin dipanggil
barang = str(input("masukkan nama barang : ")) # meminta input nama barang (string)
berat = int(input("masukkan berat ikan : "))  # meminta input nama barang (interger)
lebar = float(input("masukkan lebar ikan : ")) # meminta input nama barang (float)
hidup = bool(input("apakah ikannya hidup? : ")) # meminta input nama barang (boolean)

#Baris bawah berisi output atau keluaran dari sebuah data yang dipanggil
print ("Nama barang :", barang )
print ("Berat barang :", berat, "gram")
print ("tinggi barang :", lebar, "mm")
print ("Kondisi ikan ?", hidup)
