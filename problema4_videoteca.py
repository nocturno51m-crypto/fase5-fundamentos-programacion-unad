"""
Nombre: Luis Enrique Tarazona Patiño
Curso: Fundamentos de Programación (213022)
Actividad: Fase 5 - Evaluación Final POA
Problema 4: Catálogo de videoteca digital
Descripción: Programa estructurado que gestiona una matriz de títulos de una
videoteca digital y cuenta cuántos cumplen simultáneamente con un umbral de
calificación y un año mínimo de lanzamiento.
"""


def crear_catalogo():
    """
    Crea y retorna la matriz del catálogo con 8 títulos.
    Formato por fila: [Título, Año de lanzamiento, Calificación (1 a 10), Género]
    """
    catalogo = [
        ["Interestelar", 2014, 8.7, "Ciencia Ficción"],
        ["Parásitos", 2019, 8.5, "Suspenso"],
        ["El Padrino", 1972, 9.2, "Drama"],
        ["Duna: Parte Dos", 2024, 8.6, "Ciencia Ficción"],
        ["Spider-Man: A través del Spider-Verso", 2023, 8.7, "Animación"],
        ["Rápidos y Furiosos X", 2023, 5.8, "Acción"],
        ["Matrix", 1999, 8.7, "Ciencia Ficción"],
        ["Oppenheimer", 2023, 8.3, "Biografía"],
    ]
    return catalogo


def mostrar_catalogo(catalogo):
    """Muestra en consola todos los títulos almacenados en la matriz."""
    print("\n=== CATÁLOGO DE LA VIDEOTECA DIGITAL ===")
    print(f"{'Título':<40} | {'Año':<6} | {'Calif.':<6} | {'Género'}")
    print("-" * 75)
    for fila in catalogo:
        titulo, anio, calificacion, genero = fila
        print(f"{titulo:<40} | {anio:<6} | {calificacion:<6.1f} | {genero}")


def solicitar_calificacion():
    """Solicita y valida que el umbral de calificación esté entre 1 y 10."""
    while True:
        try:
            umbral = float(input("\nIngrese la calificación mínima (1.0 a 10.0): "))
            if 1.0 <= umbral <= 10.0:
                return umbral
            else:
                print("Error: La calificación debe estar entre 1 y 10.")
        except ValueError:
            print("Error: Ingrese un valor numérico válido (ejemplo: 8.0).")


def solicitar_anio():
    """Solicita y valida que el año límite sea un número entero coherente."""
    while True:
        try:
            anio = int(input("Ingrese el año límite de lanzamiento (ej. 2020): "))
            if 1900 <= anio <= 2026:
                return anio
            else:
                print("Error: Ingrese un año válido entre 1900 y 2026.")
        except ValueError:
            print("Error: Ingrese un número entero válido.")


def contar_titulos_criterios(catalogo, umbral_calificacion, anio_limite):
    """
    Cuenta los títulos que cumplen simultáneamente:
    - Calificación >= umbral_calificacion
    - Año de lanzamiento >= anio_limite
    Retorna el conteo total y la lista de títulos que cumplen ambos criterios.
    """
    contador = 0
    titulos_cumplen = []

    for fila in catalogo:
        titulo = fila[0]
        anio = fila[1]
        calificacion = fila[2]

        if calificacion >= umbral_calificacion and anio >= anio_limite:
            contador += 1
            titulos_cumplen.append(fila)

    return contador, titulos_cumplen


def main():
    """Función principal que coordina la ejecución secuencial del programa."""
    catalogo = crear_catalogo()
    mostrar_catalogo(catalogo)

    continuar = "s"
    while continuar == "s":
        umbral_calificacion = solicitar_calificacion()
        anio_limite = solicitar_anio()

        total, encontrados = contar_titulos_criterios(
            catalogo, umbral_calificacion, anio_limite
        )

        print("\n=== RESULTADO DE LA BÚSQUEDA ===")
        print(
            f"Criterios: Calificación >= {umbral_calificacion} y Año >= {anio_limite}"
        )
        print(f"Total de títulos que cumplen ambos criterios: {total}")

        if total > 0:
            print("\nTítulos encontrados:")
            for item in encontrados:
                print(f" - {item[0]} ({item[1]}) | Calificación: {item[2]} | {item[3]}")
        else:
            print("Ningún título del catálogo cumple simultáneamente con ambos criterios.")

        continuar = input("\n¿Desea realizar otra consulta? (s/n): ").strip().lower()

    print("\nPrograma finalizado.")


if __name__ == "__main__":
    main()
