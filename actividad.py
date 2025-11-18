inventario = {
    {"leche clavel": 3},
    {"jugo de naranja":6},
    {"sodas sprite": 15}    
    }

while True:
    print("menu de inventario")
    print("mostrar inventario")
    print("agregar producto")
    print("actualizar cantidad")
    print("eliminar producto")
    print("salir")
    opcion = input("opcion:")

def mostrar_inventario(inventario):
    for producto, cantidad in inventario.items():
        print(producto,cantidad,sep=": ")

def agregar_producto(inventario):
    producto = input("ingresa el producto")
    cantidad = int(input("ingresa la cantidad"))
    inventario[producto]= cantidad

def actualizar_cantidad(inventario):
     producto = input("que producto quieres actualizar? : ")
    cantidad = int(input("ingresa la cantidad"))
    inventario[producto]= cantidad
if opcion == "1":
   mostrar_inventario()
elif opcion == "2":
    agregar_producto(inventario)
elif opcion == "3":
   
elif opcion == "4":
 
elif opcion == "5":
    print("saliendo del programa")
    











