dispositivos = []
cantidad = input("¿cuantos dispositivos deseas registrar?")

def menu():
    print("tabla de  dispositivos")
    print("consultar el gasto energetico y costo mensual de los dispositivos")
    print("calcular el consumo y costo total mensual")
    print("salir")

def opcion1(dispositivos):
    print("nombre/", "horas/", "costo/", sep="\t")
    for dispositivo in dispositivos:
        print(dispositivo[0]+"/",dispositivo[1]+"/",dispositivo[2]+"/",sep="\t")

def consumo_mensual(Watts, Horas):
    return(Horas * Watts *30)/1000

def opcion2(dispositivos):
    nombre = input("ingresa el nombre del dispositivo qie quieres buscar: ")
    for dispositivo in dispositivos:
        if nombre == dispositivo[0]:
            print("nombre/", "horas/", "costo/", sep="\t")
            print(dispositivo[0]+"/",str(dispositivo[1])+"/",str(dispositivo[2])+"/",sep="\t")
            print(consumo_mensual(dispositivo[1], dispositivo[2]))

def opcion3(dispositivos):
    return(consumo_mensual(dispositivos)*[0])

def opcion4():
    print("gracias por utilizar nuestra calculadora")


for i in range(num_dispositivo):
    print("agrega los datos del dispositivo: ")
    nombre = input("¿cual es el nombre del dispositivo?")
    watts = int(input("consumo de watts: "))
    horas = int(input("¿cuantas horas lo usas al dia?"))
    costo = float(input("¿costo por kWh(mxn)?"))
    dispoditivo = [nombre, watts, horas, costo]
    dispositivos.append(dispositivo)
    print("dispositivo agregado")

while True:
    menu()
    opcion =(input("selecciona una opcion: "))
    if opcion == "1":
        opcion1(dispositivos)
    elif opcion == "2":
        opcion2(dispositivos)
    elif opcion == "3":
        opcion3(dispositivos)
    elif opcion == "4": 
        opcion4(dispositivos)
    else:
        print("opcion no valida")








