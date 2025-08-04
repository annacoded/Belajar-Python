def ubah_nilai():
    nilai = int(input("Masukkan Nilai : "))

    angka = [80, 70, 60, 50, 0]
    huruf = ["A", "B", "C", "D", "E"]

    for i in range (angka, huruf): 
        if nilai > angka:
            print (huruf) 
            break

ubah_nilai()