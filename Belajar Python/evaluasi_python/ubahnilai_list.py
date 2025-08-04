# Jawaban No 3
# 3.2

def ubah_nilai():
    nilai = int(input("Masukkan Nilai : "))

    angka = [80, 70, 60, 50, 0]
    huruf = ["A", "B", "C", "D", "E"]

    for i in range(len(angka)): 
        if nilai >= angka[i]:
            print (huruf[i]) 
            break

ubah_nilai()


