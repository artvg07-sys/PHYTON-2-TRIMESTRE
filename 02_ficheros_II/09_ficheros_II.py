# 4. Filtrar archivos .txt: join() une rutas de forma portable.
# endswith() verifica la extensión; isfile() excluye directorios.
import os

ruta = "."
contador = 0
for nombre in os.listdir(ruta):
    ruta_completa = os.path.join(ruta, nombre)
    if os.path.isfile(ruta_completa) and nombre.endswith(".txt"):
        print(nombre)
        contador += 1
print(f"Total: {contador}")

# Alternativa del temario con pathlib: Path representa rutas como objetos.
from pathlib import Path

for elemento in Path(".").iterdir():
    if elemento.is_file() and elemento.suffix == ".txt":
        print(elemento.name)

