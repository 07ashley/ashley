# ===== Datos =====
biblioteca = [
{"titulo": "Cien años de soledad", "autor": "Gabriel García Márquez", "anio":
1967, "genero": "Novela", "fecha_registro": (1, 3, 2023)},
{"titulo": "1984", "autor": "George Orwell", "anio": 1949, "genero":
"Distopía", "fecha_registro": (12, 5, 2023)},
{"titulo": "Don Quijote de la Mancha", "autor": "Miguel de Cervantes", "anio":
1605, "genero": "Novela", "fecha_registro": (20, 8, 2023)},
{"titulo": "El Principito", "autor": "Antoine de Saint-Exupéry", "anio": 1943,
"genero": "Fábula", "fecha_registro": (7, 6, 2023)},
{"titulo": "Crimen y castigo", "autor": "Fiódor Dostoievski", "anio": 1866,
"genero": "Novela", "fecha_registro": (15, 4, 2023)},
{"titulo": "Rayuela", "autor": "Julio Cortázar", "anio": 1963, "genero":
"Novela", "fecha_registro": (22, 7, 2023)},
{"titulo": "Fahrenheit 451", "autor": "Ray Bradbury", "anio": 1953, "genero":
"Ciencia ficción", "fecha_registro": (30, 9, 2023)},
{"titulo": "La Odisea", "autor": "Homero", "anio": -800, "genero": "Épica",
"fecha_registro": (11, 10, 2023)},
{"titulo": "Pedro Páramo", "autor": "Juan Rulfo", "anio": 1955, "genero":
"Novela", "fecha_registro": (3, 11, 2023)},
{"titulo": "Orgullo y prejuicio", "autor": "Jane Austen", "anio": 1813,
"genero": "Romántica", "fecha_registro": (25, 12, 2023)},
{"titulo": "Drácula", "autor": "Bram Stoker", "anio": 1897, "genero": "Terror",
"fecha_registro": (5, 1, 2024)},
{"titulo": "La sombra del viento", "autor": "Carlos Ruiz Zafón", "anio": 2001,
"genero": "Novela", "fecha_registro": (14, 2, 2024)}
]
  # cada libro: {"titulo": str, "autor": str, "anio": int, "genero": str, "fecha_registro": (d, m, a)}

# ===== Utilidades =====
def normalizar(texto):
    texto = texto.strip()
    texto = texto.lower()
    return texto

# ===== Excepción personalizada =====
class LibroNoEncontradoError(Exception):
    pass

# ===== Funciones principales =====
def registrar_libro():
    try:
        print("\nRegistro de nuevo libro:")
        titulo = input("Título: ")
        autor = input("Autor: ")
        anio = int(input("Año de publicación: "))
        genero = input("Género: ")
        dia = int(input("Día de registro: "))
        mes = int(input("Mes de registro: "))
        año_registro = int(input("Año de registro: "))
        libro = {
            "titulo": normalizar(titulo),
            "autor": normalizar(autor),
            "anio": anio,
            "genero": genero,
            "fecha_registro": (dia, mes, año_registro)
        }
        biblioteca.append(libro)
        print("Libro agregado correctamente.")
    except:
        print("Error: datos inválidos.")

def consultar_libros():
    print("\nListado de libros:")
    if len(biblioteca) == 0:
        print("No hay libros registrados.")
    else:
        for i in range(len(biblioteca)):
            libro = biblioteca[i]
            print("Libro", i + 1)
            print("Título:", libro["titulo"])
            print("Autor:", libro["autor"])
            print("Año:", libro["anio"])
            print("Género:", libro["genero"])
            print("Fecha de registro:", libro["fecha_registro"])
            print("----------------------")

def buscar_libro():
    titulo = input("Ingrese el título a buscar: ")
    titulo = normalizar(titulo)
    encontrado = False
    for libro in biblioteca:
        if libro["titulo"] == titulo:
            print("Libro encontrado:")
            print(libro)
            encontrado = True
    if not encontrado:
        raise LibroNoEncontradoError("El libro no está en la biblioteca.")

def eliminar_libro():
    titulo = input("Ingrese el título a eliminar: ")
    titulo = normalizar(titulo)
    eliminado = False
    for libro in biblioteca:
        if libro["titulo"] == titulo:
            biblioteca.remove(libro)
            print("Libro eliminado.")
            eliminado = True
            break
    if not eliminado:
        raise LibroNoEncontradoError("No se encontró el libro.")

def estadisticas():
    print("\nEstadísticas de la biblioteca:")
    total = len(biblioteca)
    print("Total de libros:", total)

    autores = {}
    generos = {}

    for libro in biblioteca:
        autor = libro["autor"]
        genero = libro["genero"]

        if autor in autores:
            autores[autor] = autores[autor] + 1
        else:
            autores[autor] = 1

        if genero in generos:
            generos[genero] = generos[genero] + 1
        else:
            generos[genero] = 1

    autor_top = ""
    cantidad_autor = 0
    for autor in autores:
        if autores[autor] > cantidad_autor:
            cantidad_autor = autores[autor]
            autor_top = autor

    genero_top = ""
    cantidad_genero = 0
    for genero in generos:
        if generos[genero] > cantidad_genero:
            cantidad_genero = generos[genero]
            genero_top = genero

    print("Autor con más libros:", autor_top)
    print("Género más frecuente:", genero_top)

# ===== Menú principal =====
def mostrar_menu():
    print("\n=== GESTOR DE BIBLIOTECA DIGITAL ===")
    print("1. Registrar libro")
    print("2. Consultar libros")
    print("3. Buscar libro")
    print("4. Eliminar libro")
    print("5. Ver estadísticas")
    print("6. Salir")

def main():
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción (1-6): ").strip()
        try:
            if opcion == "1":
                registrar_libro()
            elif opcion == "2":
                consultar_libros()
            elif opcion == "3":
                buscar_libro()
            elif opcion == "4":
                eliminar_libro()
            elif opcion == "5":
                estadisticas()
            elif opcion == "6":
                print("Saliendo... ¡Gracias por usar el sistema!")
                break
            else:
                print("Opción no válida. Intente de nuevo.")
        except LibroNoEncontradoError as e:
            print("Error:", e)
        except ValueError as e:
            print("Entrada inválida:", e)
        except Exception as e:
            print("Ha ocurrido un error no esperado:", e)

if __name__ == "_main_":
    main()
