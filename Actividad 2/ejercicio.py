# Sistema de registro en gimnasio

# Paso 1: Preguntar cuántos clientes se registrarán
num_clientes = int(input("¿Cuántos clientes se registrarán? "))

# Paso 2: Variables acumuladoras
ingresos_totales = 0
suma_edades = 0
contador_clientes = 0

# Paso 3: Ciclo para registrar a cada cliente
# Aquí se debe programar:
#   - Input de nombre, edad, membresía y tipo de persona
# Membresia
normal = 0
premium = 0
vip = 0
# Edades


#   - Validaciones

#   - Cálculo de tarifas con descuentos
#   - Uso de continue y break
#   - Acumuladores y concatenación para el resumen

# Ejemplo de cómo guardar en el resumen 
# resumen_clientes += "Nombre: " + nombre + " | ... + ... + ... "\n"

# Paso 4: Al final del ciclo imprimir el reporte
# =====================================
#   REPORTE FINAL - GIMNASIO
# =====================================

# Total de clientes registrados: 3

# Resumen de clientes:
# Nombre: Ana | Edad: 16 | Membresía: Básica | Pago: $170
# Nombre: Luis | Edad: 35 | Membresía: VIP | Pago: $700
# Nombre: Carmen | Edad: 62 | Membresía: Premium | Pago: $324

# -------------------------------------
# Total de ingresos: $1194
# Promedio de edad: 37.67 años
# Clientes por membresía - Básica: 1  Premium: 1  VIP: 1
# Cliente más joven: Ana con 16 años
# Cliente de mayor edad: Carmen con 62 años
# ====================================