# Belajar Continue
# continue = skip
# melewatkan (skip) sisa kode di dalam sebuah perulangan
# pada iterasi saat ini dan langsung melanjutkan ke iterasi berikutnya.

# disini kan range angka 1 sampai 100
# nah kalau mau menampilkan genap saja atau ganjil saja
# tambahkan continue setelah kondisi
# seperti di bawah ini If i % 2 hasilnya genap
# fungsi continue dia akan mengskip yang hasil nya genap
# maka hasilnya adalah ganji
for i in range(1, 100):
    if i % 2 == 0:
        continue
    print(i)