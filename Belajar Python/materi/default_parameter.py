# Belajar Default Argument Value
# men set default value ketika kode program itu menmanggil method tetapi tidak memasukkan parameternya


def say_hello(name = "Bona"): #ini default parameter
    print(f"Hello {name}")

say_hello("Nana")
say_hello()

def say_hello(first_name = "Arda", last_name = ""): #ini default parameter keduanya harus ada default, jika tidak akan error
    print(f"Hello {first_name} -{last_name}")

say_hello("Nana")
say_hello()

def say_hello(first_name = "Arda", last_name = ""): #ini default parameter keduanya harus ada default, jika tidak akan error
    print(f"Hello {first_name} {last_name}")

say_hello("Nana")
say_hello(last_name="Guler", first_name="Arda") #posisinya dibolak balik gapapa, tapi parameternya harus di mention
say_hello("Guler", "Arda") #kebalik karna parameternya gak dimention
