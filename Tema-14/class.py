alumno = {"nombre":"edgar", "edad":25, "carrera":"TI","materias":{"fundamentos de programacion": 90,"ingles":}}
clave = "nombre"

print(alumno["nombre"])

alumno["nombre"] = "Jose"

print(alumno["nombre"])

alumno["nombre"] = "Jose"

alumno["calificacion"] = 86
print(alumno)
# del alumno["edad"]
# print(alumno)

for k in alumno:
    print(k)

for v in alumno.values():
    print(v)

promedio = 0
for k,v in alumno.items():
    if k == "materias":
        suma = 0
        for v in k.values():
            suma += valores
            alumno["promedio"] = suma / len(v)
alumno["promedio"] = promedio

print(alumno)
           