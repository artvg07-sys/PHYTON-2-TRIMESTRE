# 2. os.path.exists() indica si una ruta existe (True o False).
# No distingue archivo y directorio ni garantiza permisos de lectura.
import os

FICHERO = "config.ini"
if os.path.exists(FICHERO):
    try:
        with open(FICHERO, "r", encoding="utf-8") as f:
            print(f.read())
    except OSError as e:
        print(f"No se pudo leer: {e}")
else:
    print("Configuración no encontrada")

