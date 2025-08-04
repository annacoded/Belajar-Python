# Belajar Set (tipe data)
# list => [] menerima data yang sama
# tuple => () menerima data yang sama
# set => {} data harus unik, kalau data sama akan dihapus
# set cuman nerima 1 data yang unik
# set tidak menerima data duplikat
# set tidak mendukung pengambilan data menggunakan indeks [0]
# tidak ada operasi mengubah data
# cuman bisa menambah dan menghapus data
# posisi urutan data berubah setiapwaktu

nama = {"Nana", "Arda", "Nana", "Arda", "Juan"}

#untuk menambahkan data gunakan add
nama.add("Kiki")
for data in nama:
    print(data)

nama.remove ("Arda")

print(nama)