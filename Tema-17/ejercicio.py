# nombre_archivo = input("ingresa el nombre del archivo")

# f1 = input("ingresa la primer frase")
# f2 = input("ingresa la segunda frase")
# f3 = input("ingresa la tercer frase")

# with open (nombre_archivo + ".txt", "w") as f:
#     f.write(f1)
#     f.write("\n")
#     f.write(f2)
#     f.write("\n")
#     f.write(f3)
#     f.write("\n")


num_libros = int(input("¿cuantos libros deseas registrar?"))

libros = []

for i in range(num_libros):
    titulo = input("ingresa el titulo del libro")
    autor = input ("ingresa el autor del libro")
    anio = input("ingresa el año del libro")
    libro = [titulo,autor,anio]
    libros.append(libro) 

with open("biblioteca.txt", "w") as f:
    for libro in libros:
       f.write(f"titulo:{libro[0]}\n")
       f.write(f"autor:{libro[1]}\n")
       f.write(f"anio:{libro[2]}n\n")
       

       
 