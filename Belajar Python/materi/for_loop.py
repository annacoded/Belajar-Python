#Belajar For Loop

pelanggan = ["umji", "una", "sinb", "naya"]

pelanggan.append("aba")
pelanggan.append("duasa")

#Mengakses semua nama pelanggan?
#print(pelanggan[0])
#print(pelanggan[1])
#print(pelanggan[2])
#pint(pelanggan[3])
#diatas ini manual, gak bisa untuk data yang banyak

#pake ini
for nama in pelanggan:
    print("===============================")
    print(f"Nama Pelanggan : {nama}")
