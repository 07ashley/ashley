def menu():
    print("agenda de contactos")
    print("añadir contacto")
    print("mostrar contactos")
    print("buscar contacto")
    print("salir")

def agregar_contacto(lista):
    nombre = input("ingresa tu nombre: ")
    telefono = input("ingresa tu telelfono: ")
    correo = input("ingresa tu correo: ")
    contacto = [nombre, telefono, correo]
    lista.append(contacto)
    print("contacto agregado")

def mostrar_contactos(lista):
    print("nombre|", "telefono|", "correo|", sep="\t")
    for contacto in lista:
        print(contacto[0]+"|",contacto[1]+"|",contacto[2]+"|",sep="\t")

def buscar_contacto(lista):
    nombre = input("nombre de contacto a buscar: ")
    for contacto in lista:
     if nombre == contacto[0]:
       print

def salir():
    print("adios amigo")




lista=[]
while True:
    mostrar_menu()
    op=input("opcion: ")

    if op=="1":
        agregar_contacto(lista)
    elif op=="2":
        mostrar_contacto(lista)
    elif op=="3":
        buscar_contacto(lista)
    elif op=="4":
        print("adios amigo")
    else:
        print("opcion no valida")