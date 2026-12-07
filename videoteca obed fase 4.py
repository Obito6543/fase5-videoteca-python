Python 3.14.5 (tags/v3.14.5:5607950, May 10 2026, 10:43:50) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
# Problema 4 - Videoteca Digital
... # Matriz de películas
... peliculas = [
...     ["Interestelar", 2014, 9.0, "Ciencia Ficción"],
...     ["Joker", 2019, 8.5, "Drama"],
...     ["Matrix", 1999, 9.0, "Ciencia Ficción"],
...     ["Avatar", 2022, 8.0, "Acción"],
...     ["Oppenheimer", 2023, 9.2, "Drama"],
...     ["Intensamente 2", 2024, 8.7, "Animación"],
...     ["Batman", 2022, 7.9, "Acción"]
... ]
... # Función para contar los títulos que cumplen los criterios
... def contar_titulos(lista_peliculas, calificacion_minima, año_limite):
...     contador = 0
...     print("\nTítulos que cumplen los criterios:")
...     for pelicula in lista_peliculas:
...         titulo = pelicula[0]
...         año = pelicula[1]
...         calificacion = pelicula[2]
...         if calificacion >= calificacion_minima and año >= año_limite:
...             print("-", titulo)
...             contador += 1
...     return contador
... # Programa principal
... print("===== VIDEOTECA DIGITAL =====")
... calificacion_minima = float(
...     input("Ingrese la calificación mínima: ")
... )
... año_limite = int(
...     input("Ingrese el año límite: ")
... )
... resultado = contar_titulos(
...     peliculas,
...     calificacion_minima,
...     año_limite
... )
... print("\nCantidad total de títulos encontrados:", resultado)
... input("\nPresione Enter para finalizar...")
... 
... 
