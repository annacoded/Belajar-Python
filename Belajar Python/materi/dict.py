# Belajar Tipe Data Dictionary
# pakai key dan value
# akses data gunakan string bukan int
customer = {"Name": "Eko", "Age": 30, "Address" : "Banjar"}
#name = adalah key
#eko= value
name = customer["Name"]
age = customer["Age"]
address = customer["Address"]

for key in customer:
    value = customer[key]
    print(f"{key}:{value}")

print(customer.items())


customer = {"Name": "Eko", "Age": 30, "Address" : "Banjar"}
#name = adalah key
#eko= value
name = customer["Name"]
age = customer["Age"]
address = customer["Address"]

for key, value in customer.items():
    print(f"{key}:{value}")



customer = {"Name": "Eko", "Age": 30, "Address" : "Banjar"}
#name = adalah key
#eko= value
name = customer["Name"]
age = customer["Age"]
address = customer["Address"]

customer["Company"] = "X"
customer["Name"] = "Eko Kuriawan"

#remove data 
del customer ["Address"]

for key, value in customer.items():
    print(f"{key}:{value}")



