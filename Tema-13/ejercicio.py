# materias = ("matematicas", "biologia", "historia", "fundamentos de programacion", "fisica")

# print("primera materia:", materias[0])
# print("ultima materia:" , materias[-1])

# if "fundamentos de programacion" in materias:
#     print("si esta fundamentos de programacion")

# else:
#   print("no esta fundamentos de programacion")

# matricula = print("ingresa tu matricula")
# nombre  = print("ingresa tu nombre ")
# edad = print("ingresa tu edad")
# carrera = print("ingresa tu carrera")

# alumno = (matricula, nombre, edad, carrera)

# print(alumno)

# print("datos del alumno")
# print("matricula: ", alumno[0])
# print("nombre: ", alumno[1])
# print("edad: ", alumno[2])
# print("carrera: ", alumno[3])

def menu():
    print("registrar contactos")
    print("mostrar contactos")
    print("buscar contacto")
    print("salir")

    return input("selcciona una opcion: ")

def plantilla_contacto(lista):
    if len(lista) !=0:
       print("nombre", "telefono", "correo", sep="\t")
       for contacto in lista:
           print(contacto[0],contacto[1],contacto[2],sep="\t")


def registrar_contacto(lista):
    nombre = input("ingresa tu nombre: ")
    if buscar_contacto(mombre,lista) !=False:
        print("contacto ya existente")
        return
    

telefono = input("ingresa tu telefono: ")
correo = input("ingresa tu correo: ")

nuevo_contacto = (nombre, telefono, correo)
lista.append(nuevo_contacto)
return lista
    

def buscar_contacto(nombre,lista):
    for contacto in lista:
        if nombre in contacto:
            return contacto
        return False



contactos = []
while True:
    menu()
    opcion = input("selecciona una opcion: ")

    if opcion == "1":
        registrar_contacto()
    elif opcion == "2":
        nombre = input("nombre a buscar: ")
        contacto = buscar_contacto
        if contacto != False:
            plantilla_contacto([contacto])
            continue
        print("contacto no encontrado")
    elif opcion == "3":
        buscar_contacto()
    elif opcion == "4":
        print("se a salido del programa")
