archivo = open("ventas.csv", "r")
lineas = archivo.readlines()
archivo.close()


ventas = []
for linea in lineas[1:]:
    partes = linea.strip().split(",")
    nombre = partes[0]
    producto = partes[1]
    costo = int(partes[2])
    ventas.append([nombre, producto, costo])

# Mostrar todas las ventas
print("\nVentas registradas:")
for v in ventas:
    print(v[0], "compró", v[1], "por $", v[2])

# Calcular totales por cliente
totales = {}
for v in ventas:
    if v[0] in totales:
        totales[v[0]] += v[2]
    else:
        totales[v[0]] = v[2]

# Mostrar totales
print("\nTotales por cliente:")
for nombre in totales:
    print(nombre, "gastó $", totales[nombre])

# Total general
print("\nTotal general:", sum(totales.values()))

# Buscar cliente
buscar = input("\nBuscar cliente: ")
for v in ventas:
    if v[0].lower() == buscar.lower():
        print(v[1], "-", "$", v[2])