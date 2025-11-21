# archivo = open("materias.txt", "r")
# # print(archivo.read())

# print(archivo.readline(0))

# for i in range(3):
#     if archivo.readline() == "matematicas\n":
#         print("si hay matematicas")
#         print(archivo.readline())

# print(archivo.readline())
# print(archivo.readline())
# print(archivo.readline())

# for linea in archivo:
#     if linea == "matematicas\n":
#         print("si hay matematicas")
#         print(linea)

import csv

alumnos = []
with open("datos.csv","r") as file:
    reader = csv.DictReader(file)
    for fila in reader:
        alumnos.append(fila)

        # print(f"hola {fila["nombre"]} tu edad es {fila["edad"]}")
        

print(alumnos)

for alumno in alumnos:
    if alumno["nombre"] == "maria":
        alumno["edad"] == 24
print(alumnos)

fieldnames = ["nombre", "edad"]
with open("datos.csv", "w", newline="") as archivo:
    writer = csv.DictWriter(archivo,["nombre","edad"])
    writer.writeheader()
    writer.writerow(alumnos)
