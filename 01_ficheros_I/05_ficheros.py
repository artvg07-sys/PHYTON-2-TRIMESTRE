# 5. Lectura por líneas: for evita cargar un log entero en memoria.
# strip() quita espacios y saltos de línea de los extremos de la cadena.
FICHERO = "config.ini"
try:
    with open(FICHERO, "r", encoding="utf-8") as f:
        for linea in f:
            linea_limpia = linea.strip()
            if linea_limpia:
                print(f"Línea: {linea_limpia}")
except FileNotFoundError:
    print(f"No existe {FICHERO}")
# Prueba a quitar strip() y observa los saltos de línea.

