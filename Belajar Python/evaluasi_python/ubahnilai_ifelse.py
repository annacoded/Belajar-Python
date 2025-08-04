# Jawaban No 3
# 3.1

#pakai fungsi ubah
def ubah_nilai():
    nilai = int(input("Masukkan Nilai : "))

    if (nilai > 80):
        print ("A")
    elif (nilai > 70):
        print ("B")
    elif (nilai > 60):
        print ("C")
    elif (nilai > 50):
        print ("D")
    else: 
        print ("E")

ubah_nilai()

