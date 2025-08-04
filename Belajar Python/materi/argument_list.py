# Belajar Argument List

def jumlahkan(satu, dua, tiga):
    total = satu + dua + tiga
    print(f"Total{[satu, dua, tiga]} = {total}")

jumlahkan(10,20,20)

def jumlahkan(satu, dua, tiga=0):
    total = satu + dua + tiga
    print(f"Total{[satu, dua, tiga]} = {total}")

jumlahkan(10,20)

# Argumen List buat parameter banyak
def jumlahkan(*list_angka):
    total = 0
    for angka in list_angka:
        total = total + angka
    print(f"Total{list_angka} = {total}")

jumlahkan (10,10,10)

def jumlahkan(x, *list_angka):
    total = 0
    for angka in list_angka:
        total = total + angka
    print(f"Total{list_angka} = {total}")

jumlahkan (20,10,10,10)


