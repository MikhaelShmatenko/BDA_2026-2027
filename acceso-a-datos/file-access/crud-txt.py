from faker import Faker
import random
import os

fake = Faker()

numAleatorio = random.randint(10, 500)

"""
fila = ""
for i in range(numAleatorio):
    fila="Nombre: " + fake.name_female()
    with open("./acceso-a-datos/file-access/spam.txt", "a") as f:
        print(fila, file=f)
"""

"""     
filas = ""

# Para archivos pequeños
with open("./acceso-a-datos/file-access/spam.txt", "r") as f:
    filas = f.readlines()
    for f in filas:
        print(f)     

# Para archivos grandes
with open("./acceso-a-datos/file-access/spam.txt", "r") as f:
    for linea in f:
        print(linea)
"""            

# Modifica las lineas cuyo nombre empiece por m o n
filas = "" 
with open("./acceso-a-datos/file-access/spam.txt", "r") as f:
    with open("./acceso-a-datos/file-access/spam-new.txt", "w") as fNew:
        for linea in f:
            if (linea.lower().startswith("nombre: m") or linea.lower().startswith("nombre: n")):
                print("DELETE", file=fNew)
            else:
                fNew.write(linea)

with open("./acceso-a-datos/file-access/spam.txt", "w") as f:
    with open("./acceso-a-datos/file-access/spam-new.txt", "r") as fNew:
        for linea in fNew:
            f.write(linea)

os.remove("./acceso-a-datos/file-access/spam-new.txt")
