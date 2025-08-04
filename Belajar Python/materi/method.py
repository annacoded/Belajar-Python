# Belajar Membuat Method / Function
# tempat menyimpan kode blok,dimana kode blok ini akan dieksekusi , apabila kita memanggilnya

nama = []

def print_nama():
    print("===================")
    for data in nama:
        print(data)

nama.append("arda")
print_nama()

nama.append("siti")
print_nama()

nama.append("kiki")
print_nama()