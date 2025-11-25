# UTN-TPI-JUAREZ-CRISTIAN
# Gestión de Datos de Países - TRABAJO PRACTICO INTEGRADOR - PROGRAMACION I

## Descripción
Programa en Python para administrar un conjunto de países con atributos: nombre, población, superficie y continente. Permite agregar-actualizar países, buscar, filtrar, ordenar y calcular estadísticas básicas.

## Archivos
- `paises.csv` - dataset base.
- `TPI_gestor_paises.py` - código fuente.
- `informe_teorico` - marco teórico.
- `capturas` - capturas de pantalla de ejecución.
- `video_tutorial`.

## Requisitos
- Python 3.8+ (probado en 3.11)
- No requiere librerías externas (usa `csv` y `os`).

## Uso
1. Colocar `paises.csv` en la misma carpeta (opcional; si no existe se inicia vacío).
2. Ejecutar: 
python TPI_gestor_paises.py

3. Usar el menú para realizar operaciones. Guardar manualmente con la opción 8 o al salir cuando se solicite.

## Ejemplos (entrada/salida)
- Agregar país: se piden `Nombre`, `Población` (int), `Superficie` (int), `Continente`.
- Buscar: ingresar parte del nombre (por ejemplo, "arg" encuentra "Argentina").

## Participación
- Integrante Cristian Juarez — desarrollo del código, validaciones, informe teórico, README, video tutorial.

## Cómo evaluar
- Verificar que CSV cargue y que las opciones funcionen.
- Revisar modularidad: cada función con responsabilidad única.
