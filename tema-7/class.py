import pdb
print("=== Sistema de Calificaciones ===")

n = int(input("Número de estudiantes: "))
suma = 0
i = 1
while i <= n:
    calificacion = int(input(f"Calificación del estudiante {i}: "))
    if calificacion < 0 or calificacion > 100:
        print("Error: calificación fuera de rango (0-100). Intente de nuevo.")
    else:
        suma += calificacion
        i += 1

breakpoint()
promedio = suma / (n) 
print("Promedio del grupo:", promedio)

if promedio >= 70:
    print("Grupo aprobado")
else:
    print("Grupo reprobado")
 




import pdb
 print("=== Calculadora de factoriales y potencias ===")

opcion = 0
while opcion != 3:
    print("\nMenú:")
    print("1. Calcular factorial")
    print("2. Calcular potencia")
    print("3. Salir")
    opcion = int(input("Seleccione una opción: "))

    if opcion == 1:
        n = int(input("Número: "))
        if n < 0:
            print("El factorial no está definido para negativos.")
        else:
            resultado = 1
            while n > 0:
                resultado *= n
                n -= 1
            print("Factorial:", resultado)

    elif opcion == 2:
        base = int(input("Base: "))
        exponente = int(input("Exponente: "))
        resultado = 1
        i = 0
        while i < exponente:
            resultado *= base
            i += 1
        print("Resultado:", resultado)

    elif opcion == 3:
        print("Adiós")
    else:
        print("Opción inválida")














saldo = 1500
intentos = 0
clave_correcta = "1234"

print("Bienvenido al cajero automático")
clave = input("Ingrese su clave: ")

while clave != clave_correcta and intentos < 3:
    print("Clave incorrecta. Intente de nuevo.")
    intentos += 1
    clave = input("Ingrese su clave: ")

if intentos == 3:
    print("Tarjeta bloqueada.")
else:
    print("Acceso concedido.")
    opcion = 0
    while opcion != 3:
        print("\nMenú:")
        print("1. Consultar saldo")
        print("2. Retirar dinero")
        print("3. Salir")
        opcion = int(input("Seleccione una opción: "))

        if opcion == 1:
            print("Saldo actual:", saldo)
        elif opcion == 2:
            retiro = int(input("Ingrese monto a retirar: "))
            if retiro > saldo:
                saldo -= retiro
                print("Retiro exitoso. Saldo restante:", saldo)
            else:
                print("Saldo insuficiente.")
        elif opcion == 3:
            print("Gracias por usar el cajero.")
        else:
            print("Opción inválida.")