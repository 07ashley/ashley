# archivo = open("datos.txt", "w")

# archivo.write("hola tecmilenio")
# archivo.write("estamos escribiendo un archivo")

# archivo.close()


# with open("datos.txt","w","a") as archivo:
#   archivo.write("hola tecmilenio\n")
#   archivo.write("estamos escribiendo un archivo\n")
#   archivo.write("este es un texto nuevo")

# materias = ["matematicas", "fisica","programacion"]
# with open("materias.txt","w")as f:
#     for materia in materias :
#         f.write(materia+"\n")

import csv

with open("datos.txt","w") as f:
    writer = csv.writer(f)
    writer.writerow(["nombre", "edad"])
    writer.writerow(["Ashley", 18])
    writer.writerow(["derek", 18])
    writer.writerow(["fernando", 18])
