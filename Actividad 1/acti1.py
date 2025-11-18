# Planificador de Viajes Exprés
print("bienvenido a tu planificador de viaje express")
# 1. Captura de datos del usuario
# Solicitar nombre del usuario
nombre = input("cual es tu nombre?")
print("muy bien", nombre, "mucho gusto")
# Solicitar ciudad de origen
ciudad_de_origen = input("de que ciudad eres?")
print("perfecto", ciudad_de_origen, "es muy bonito")
# Solicitar ciudad de destino
ciudad_de_destino = input("cual es tu ciudad de destino?")

# 2. Captura de datos del viaje
# Distancia total en kilómetros (float)
distancia = float(input("distancia total en km"))
# Velocidad promedio en km/h (float)
velocidad = float(input("velocidad promedio  estimada"))
# Precio por litro de gasolina (float)
precio = float(input("precio por litro de gasolina"))
# Rendimiento del vehículo en km/l (float)
rendimiento_vehiculo = float(input("rendimiento del vehiculo km por litro"))
# Cantidad de dinero disponible (float)
cantidad = float(input("cantidad de dinero disponible para el viaje "))

# 3. Cálculos principales
# Tiempo estimado en horas (distancia / velocidad)
tiempo_estimado_hrs_min = distancia / velocidad
# Litros de gasolina requeridos
litros_gasolina = distancia / rendimiento_vehiculo
# Costo total del combustible
costo_total_combustible = litros_gasolina * precio
# Verificar si el dinero disponible es suficiente (relacional)
dinero = cantidad>= costo_total_combustible
# Tiempo total con pausas (2 pausas de 15 min cada una)
tiempo_total_hrs = tiempo_estimado_hrs_min + 30

# 4. Mostrar resultados
print("resultados finales del viaje")
print(nombre)
# Origen: [Ciudad origen]
print("origen", ciudad_de_origen)
# Destino: [Ciudad destino]
print("tu destino es",ciudad_de_destino)
# Tiempo estimado (sin pausas): Xh Ymin
print("tiempo estimado sin pausas",tiempo_estimado_hrs_min)
# Tiempo estimado (con pausas): Xh Ymin
print("tiempo estimado con pausas", tiempo_total_hrs)
# Litros de gasolina requeridos: XX.X L
print("litros de gasolina requeridos",litros_gasolina)
# Costo de gasolina: $XXXX.XX
print("costo de gasolina", costo_total_combustible)
("/n")
# Presupuesto suficiente: Sí/No
print("cuentas con dinero suficiente", dinero,)
