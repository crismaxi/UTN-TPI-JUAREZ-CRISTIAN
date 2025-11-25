# TPI_gestor_paises.py
# Gestión de datos de países: lectura CSV, CRUD básico, filtros, ordenamientos, estadísticas.
# Archivo comentado paso a paso para facilitar lectura.
# Alumno: Cristian Maximiliano Juarez
# Uso: python TPI_gestor_paises.py

import csv
import os
from typing import List, Dict, Optional, Tuple

# -----------------------------
# Configuración / Constantes
# -----------------------------

# Nombre del archivo CSV donde se guarda/lee el catálogo de países.
CSV_FILE = "paises.csv"

# Campos que debe tener el CSV y el DictWriter/DictReader
CAMPOS = ["nombre", "poblacion", "superficie", "continente"]

# -----------------------------
# Función: leer_csv
# -----------------------------
def leer_csv(ruta: str) -> List[Dict]:
    """
    Lee el archivo CSV indicado y devuelve una lista de diccionarios donde
    cada diccionario representa un país con las claves:
    'nombre', 'poblacion', 'superficie', 'continente'.

    Validaciones incluidas:
    - Si el archivo no existe devuelve lista vacía.
    - Omite filas con campos obligatorios vacíos.
    - Omite filas con errores de conversión de números (población/superficie).
    - Imprime advertencias cuando encuentra filas inválidas.
    """
    paises: List[Dict] = []

    # Si el archivo no existe, no hay nada que leer => retornar lista vacía.
    if not os.path.exists(ruta):
        return paises

    try:
        # Abrimos el archivo con encoding UTF-8 para soportar caracteres acentuados.
        with open(ruta, newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)  # Usamos DictReader para obtener dicts por fila.
            for i, row in enumerate(reader, start=1):
                try:
                    # Extraemos y limpiamos los campos esperados.
                    nombre = row.get("nombre", "").strip()
                    poblacion = int(row.get("poblacion", "").strip())
                    superficie = int(row.get("superficie", "").strip())
                    continente = row.get("continente", "").strip()

                    # Validación: campos obligatorios (nombre y continente) no vacíos.
                    if not (nombre and continente):
                        print(f" Fila {i}: campo obligatorio vacíos, se omite.")
                        continue

                    # Agregamos el país a la lista en forma de diccionario.
                    paises.append({
                        "nombre": nombre,
                        "poblacion": poblacion,
                        "superficie": superficie,
                        "continente": continente
                    })
                except (ValueError, AttributeError):
                    # Capturamos errores de conversión (ej. campo 'poblacion' no es entero)
                    print(f" Fila {i}: error de formato en números, se omite.")
    except Exception as e:
        # Cualquier otro error al abrir/leer el archivo se reporta.
        print(f"Error al leer CSV: {e}")

    return paises

# -----------------------------
# Función: guardar_csv
# -----------------------------
def guardar_csv(ruta: str, paises: List[Dict]) -> None:
    """
    Guarda la lista de países provista en un archivo CSV con las columnas definidas en CAMPOS.
    - Sobrescribe el archivo existente.
    - Usa DictWriter para escribir encabezado y filas.
    - Muestra mensaje de éxito o error.
    """
    try:
        with open(ruta, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=CAMPOS)
            writer.writeheader()
            for p in paises:
                # Aseguramos que escribimos exactamente las claves esperadas
                writer.writerow({
                    "nombre": p["nombre"],
                    "poblacion": p["poblacion"],
                    "superficie": p["superficie"],
                    "continente": p["continente"]
                })
        print(f" Correcto guardado en {ruta}.")
    except Exception as e:
        # Si falla la escritura (permisos, disco lleno, etc.) informamos.
        print(f"Error al guardar CSV: {e}")

# -----------------------------
# Función: encontrar_por_nombre
# -----------------------------
def encontrar_por_nombre(paises: List[Dict], termino: str) -> List[Dict]:
    """
    Busca países cuyo nombre contenga 'termino' (búsqueda parcial, case-insensitive).
    Devuelve una lista con las coincidencias (puede ser vacía).
    """
    termino = termino.lower().strip()
    # Recorremos la lista y devolvemos aquellos cuyo nombre contenga el término.
    return [p for p in paises if termino in p["nombre"].lower()]

# -----------------------------
# Función: agregar_pais
# -----------------------------
def agregar_pais(paises: List[Dict]) -> None:
    """
    Solicita al usuario los datos para crear un nuevo país y lo añade a la lista.
    Validaciones:
    - Nombre no este vacío.
    - No se pueda duplicar nombre (comparación case-insensitive).
    - Población y superficie deben ser enteros.
    - Continente no sea vacío.
    """
    nombre = input("Nombre: ").strip()
    if not nombre:
        print("El nombre no puede estar vacío.")
        return

    # Verificamos si ya existe un país con ese nombre (ignorando mayúsculas/minúsculas).
    if any(p["nombre"].lower() == nombre.lower() for p in paises):
        print("Ese país ya existe (nombre duplicado).")
        return

    try:
        poblacion = int(input("Población (entero): ").strip())
        superficie = int(input("Superficie km² (entero): ").strip())
    except ValueError:
        # Si la conversión falla, notificamos y cancelamos la operación.
        print("Población y superficie deben ser números enteros.")
        return

    continente = input("Continente: ").strip()
    if not continente:
        print("Continente no puede estar vacío.")
        return

    # Si todo es válido, agregamos el nuevo país a la lista.
    paises.append({
        "nombre": nombre,
        "poblacion": poblacion,
        "superficie": superficie,
        "continente": continente
    })
    print(f"País '{nombre}' agregado.")

# -----------------------------
# Función: actualizar_pais
# -----------------------------
def actualizar_pais(paises: List[Dict]) -> None:
    """
    Permite al usuario actualizar la población y/o superficie de un país.
    - Busca coincidencias por nombre parcial.
    - Si hay varias coincidencias, muestra una lista para elegir.
    - Permite dejar un campo en blanco para mantener el valor existente.
    - Valida conversiones numéricas al intentar actualizar.
    """
    termino = input("Ingrese nombre (o parte) del país a actualizar: ").strip()
    encontrados = encontrar_por_nombre(paises, termino)
    if not encontrados:
        print("No se encontró ningún país con ese nombre.")
        return

    # Mostramos las coincidencias numeradas para que el usuario elija la correcta.
    print("Coincidencias:")
    for idx, p in enumerate(encontrados, start=1):
        print(f"{idx}. {p['nombre']} - Población: {p['poblacion']} - Superficie: {p['superficie']}")

    try:
        eleccion = int(input(f"Seleccione (1-{len(encontrados)}): ").strip())
        if not (1 <= eleccion <= len(encontrados)):
            print("Selección inválida.")
            return
    except ValueError:
        print("Selección inválida.")
        return

    pais = encontrados[eleccion - 1]

    try:
        # Permitir que el usuario presione ENTER para mantener el valor actual.
        nueva_pob = input(f"Nueva población (actual {pais['poblacion']}) [presione enter para mantener]: ").strip()
        if nueva_pob:
            pais["poblacion"] = int(nueva_pob)

        nueva_sup = input(f"Nueva superficie (actual {pais['superficie']}) [presione enter para mantener]: ").strip()
        if nueva_sup:
            pais["superficie"] = int(nueva_sup)
    except ValueError:
        # Si la conversión falla, revertimos cambios parciales y notificamos.
        print("Valores numéricos inválidos. Operación cancelada.")
        return

    print(f"País '{pais['nombre']}' actualizado.")

# -----------------------------
# Funciones de filtrado
# -----------------------------

def filtrar_por_continente(paises: List[Dict], continente: str) -> List[Dict]:
    """
    Devuelve la lista de países cuyo campo 'continente' coincide exactamente
    con el valor proporcionado (case-insensitive). Esto es porque convierte ambos valores a minúsculas antes de comparar.
    """
    return [p for p in paises if p["continente"].lower() == continente.lower().strip()]

def filtrar_por_rango_poblacion(paises: List[Dict], minimo: Optional[int], maximo: Optional[int]) -> List[Dict]:
    """
    Filtra países por rango de población.
    - Si 'minimo' es None se considera sin límite inferior.
    - Si 'maximo' es None se considera sin límite superior.
    """
    res: List[Dict] = []
    for p in paises:
        if (minimo is None or p["poblacion"] >= minimo) and (maximo is None or p["poblacion"] <= maximo):
            res.append(p)
    return res

def filtrar_por_rango_superficie(paises: List[Dict], minimo: Optional[int], maximo: Optional[int]) -> List[Dict]:
    """
    Filtra países por rango de superficie.
    - Mismo comportamiento que filtrar_por_rango_poblacion pero para superficie.
    """
    res: List[Dict] = []
    for p in paises:
        if (minimo is None or p["superficie"] >= minimo) and (maximo is None or p["superficie"] <= maximo):
            res.append(p)
    return res

# -----------------------------
# Función: ordenar_paises
# -----------------------------
def ordenar_paises(paises: List[Dict], clave: str, descendente: bool=False) -> List[Dict]:
    """
    Ordena y devuelve una nueva lista de países según la clave solicitada.
    - 'clave' debe ser una de las definidas en CAMPOS: 'nombre', 'poblacion', 'superficie'.
    - Ascendente ,'descendente' controla el sentido del orden.
    - Si la clave es inválida devuelve la lista sin cambios (y muestra un mensaje).
    """
    if clave not in CAMPOS:
        print("Clave de ordenamiento inválida.")
        return paises

    # sorted() no modifica la lista original; devolvemos la lista ordenada.
    return sorted(paises, key=lambda x: x[clave], reverse=descendente)

# -----------------------------
# Función: estadisticas
# -----------------------------
def estadisticas(paises: List[Dict]) -> Dict:
    """
    Calcula estadísticas básicas del dataset:
    - País con mayor población
    - País con menor población
    - Promedio de población
    - Promedio de superficie
    - Cantidad de países por continente

    Devuelve un diccionario con estos resultados. Si la lista está vacía,
    devuelve diccionario vacío.
    """
    stats: Dict = {}
    if not paises:
        return stats

    # Encontrar país con mayor y menor población usando max/min.
    mayor = max(paises, key=lambda x: x["poblacion"])
    menor = min(paises, key=lambda x: x["poblacion"])

    # Calcular promedios (suma / cantidad)
    promedio_pob = sum(p["poblacion"] for p in paises) / len(paises)
    promedio_sup = sum(p["superficie"] for p in paises) / len(paises)

    # Contar por continente
    conteo_continente: Dict[str, int] = {}
    for p in paises:
        c = p["continente"]
        conteo_continente[c] = conteo_continente.get(c, 0) + 1

    # Mostramos resultados en el dict de salida
    stats["mayor_poblacion"] = mayor
    stats["menor_poblacion"] = menor
    stats["promedio_poblacion"] = promedio_pob
    stats["promedio_superficie"] = promedio_sup
    stats["conteo_por_continente"] = conteo_continente

    return stats

# -----------------------------
# Función: mostrar_paises
# -----------------------------
def mostrar_paises(paises: List[Dict]) -> None:
    """
    Muestra en consola la lista de países en formato tabular sencillo.
    - Si la lista está vacía informa al usuario.
    - Formatea números con separador (comas) de miles para mejor legibilidad.
    """
    if not paises:
        print("No hay países para mostrar.")
        return

    # Cabecera de la tabla con anchos fijos para una visualización ordenada.
    print(f"{'Nombre':30} | {'Población':12} | {'Superficie(km²)':14} | {'Continente'}")
    print("-" * 80)
    for p in paises:
        # El formateo {:,} añade separadores de miles (ej: 1,234,567).
        print(f"{p['nombre']:30} | {p['poblacion']:12,} | {p['superficie']:14,} | {p['continente']}")

# -----------------------------
# Función auxiliar: pedir_rango_entero
# -----------------------------
def pedir_rango_entero(prompt_min: str, prompt_max: str) -> Tuple[Optional[int], Optional[int]]:
    """
    Pide al usuario un rango de enteros (mínimo y máximo).
    - Si el usuario deja en blanco un campo se interpreta como None (sin límite).
    - Si la entrada no es convertible a int se informa y se considera None.
    - Devuelve una tupla (minimo, maximo) donde cada elemento puede ser int o None.
    """
    min_s = input(prompt_min).strip()
    max_s = input(prompt_max).strip()
    minimo: Optional[int] = None
    maximo: Optional[int] = None

    try:
        minimo = int(min_s) if min_s else None
    except ValueError:
        print("Valor mínimo inválido; se considera sin mínimo.")

    try:
        maximo = int(max_s) if max_s else None
    except ValueError:
        print("Valor máximo inválido; se considera sin máximo.")

    return minimo, maximo

# -----------------------------
# Función: menu (bucle principal)
# -----------------------------
def menu() -> None:
    """
    Función principal que maneja el menú interactivo en consola.
    - Carga datos desde CSV al inicio.
    - Permite ejecutar operaciones hasta que el usuario elija salir.
    - Ofrece opción de guardar cambios manualmente o al salir.
    """
    # Carga inicial del catálogo desde el archivo CSV.
    paises = leer_csv(CSV_FILE)

    # Bucle infinito hasta que el usuario seleccione 'Salir'.
    while True:
        print("\n=== GESTOR DE PAÍSES ===")
        print("1. Mostrar catálogo")
        print("2. Agregar país")
        print("3. Actualizar población/superficie de un país")
        print("4. Buscar país (por nombre)")
        print("5. Filtrar países")
        print("6. Ordenar países")
        print("7. Estadísticas")
        print("8. Guardar en CSV")
        print("9. Salir")
        opc = input("Elija opción: ").strip()

        # Cada opción del menú llama a la función correspondiente o ejecuta la lógica.
        if opc == "1":
            # Mostrar todo el catálogo actual en memoria.
            mostrar_paises(paises)

        elif opc == "2":
            # Pedir datos al usuario y agregar un nuevo país.
            agregar_pais(paises)

        elif opc == "3":
            # Actualizar datos numéricos de un país existente.
            actualizar_pais(paises)

        elif opc == "4":
            # Búsqueda por nombre (parcial o exacta)
            t = input("Ingrese nombre o parte del nombre: ").strip()
            res = encontrar_por_nombre(paises, t)
            if res:
                mostrar_paises(res)
            else:
                print("No hay coincidencias.")

        elif opc == "5":
            # Sub-menú para filtros: por continente, rango de población o rango de superficie.
            print("a) Por continente")
            print("b) Por rango de población")
            print("c) Por rango de superficie")
            sub = input("Elija filtro: ").strip().lower()

            if sub == "a":
                cont = input("Continente: ").strip()
                res = filtrar_por_continente(paises, cont)
                if res:
                    mostrar_paises(res)
                else:
                    print("No se encontraron países en ese continente.")

            elif sub == "b":
                minimo, maximo = pedir_rango_entero("Mín pobl (enter para sin mínimo): ", "Máx pobl (enter para sin máximo): ")
                res = filtrar_por_rango_poblacion(paises, minimo, maximo)
                if res:
                    mostrar_paises(res)
                else:
                    print("No se encontraron países en ese rango de población.")

            elif sub == "c":
                minimo, maximo = pedir_rango_entero("Mín sup (enter para sin mínimo): ", "Máx sup (enter para sin máximo): ")
                res = filtrar_por_rango_superficie(paises, minimo, maximo)
                if res:
                    mostrar_paises(res)
                else:
                    print("No se encontraron países en ese rango de superficie.")

            else:
                print("Filtro inválido.")

        elif opc == "6":
            # Ordenamiento: pedimos la clave y si es ascendente o descendente.
            print("Ordenar por: nombre / poblacion / superficie")
            clave = input("Clave: ").strip().lower()

            # Normalizamos la entrada a las claves internas válidas.
            if clave == "nombre":
                clave = "nombre"
            elif clave == "poblacion":
                clave = "poblacion"
            elif clave == "superficie":
                clave = "superficie"
            else:
                print("Clave inválida.")
                continue

            orden = input("ascendente (a) / descendente (d)? [a]: ").strip().lower()
            descendente = (orden == "d")

            # Mostramos la lista ordenada (no modificamos la lista original en memoria).
            res = ordenar_paises(paises, clave, descendente)
            mostrar_paises(res)

        elif opc == "7":
            # Calculamos y mostramos estadísticas básicas del conjunto actual.
            stats = estadisticas(paises)
            if not stats:
                print("No hay datos para calcular estadísticas.")
            else:
                mp = stats["mayor_poblacion"]
                lp = stats["menor_poblacion"]
                print(f"País con mayor población: {mp['nombre']} ({mp['poblacion']:,})")
                print(f"País con menor población: {lp['nombre']} ({lp['poblacion']:,})")
                print(f"Promedio de población: {stats['promedio_poblacion']:.2f}")
                print(f"Promedio de superficie: {stats['promedio_superficie']:.2f}")
                print("Cantidad de países por continente:")
                for k, v in stats["conteo_por_continente"].items():
                    print(f"  {k}: {v}")

        elif opc == "8":
            # Guardar manualmente los cambios hechos en memoria al archivo CSV.
            guardar_csv(CSV_FILE, paises)

        elif opc == "9":
            # Al salir preguntamos si quiere guardar los cambios antes de cerrar.
            ans = input("Desea guardar antes de salir? (s/n): ").strip().lower()
            if ans == 's':
                guardar_csv(CSV_FILE, paises)
            print("Saliendo del programa")
            break

        else:
            # Opción inválida en el menú principal.
            print("Opción inválida. Intente nuevamente.")

# -----------------------------
# Punto de entrada
# -----------------------------
if __name__ == "__main__":
    # Ejecutamos el menú principal sólo si el script se ejecuta directamente.
    menu()
