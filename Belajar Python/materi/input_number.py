# Belajar Input Number

print("Angka Pertama : ")
a = input()

print("Angka Kedua : ")
b = input()

hasil = a + b
print(f"{a} + {b} = {hasil}")
#ini hasilnya akan berupa teks bukan angka, karena tipe datanya adalah string/teks

print("Angka Pertama Lagi : ")
a = int (input())

print("Angka Kedua Lagi : ")
b = int (input())

hasil = a + b
print(f"{a} + {b} = {hasil}")
#yang ini hasilnya akan sesuai berupa penjumlahan angka
#karena tipe data yang digunakan adalah integer yaitu khusus angka