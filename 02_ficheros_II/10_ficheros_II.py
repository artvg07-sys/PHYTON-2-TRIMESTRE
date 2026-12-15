# 5. mkdir() crea directorios; rename() renombra o mueve ficheros.
# remove() elimina permanentemente un fichero: úsalo solo con datos de prueba.
# Ejecuta dentro del bloque II. Se evita sobrescribir logs existentes.
import os

carpeta = "logs"
if not os.path.exists(carpeta):
    os.mkdir(carpeta)
for nombre in os.listdir("."):
    if os.path.isfile(nombre) and nombre.endswith(".log"):
        destino = os.path.join(carpeta, nombre)
        if os.path.exists(destino):
            print(f"Ya existe {destino}; no se mueve")
        else:
            try:
                os.rename(nombre, destino)
                print(f"Movido: {nombre}")
            except OSError as e:
                print(e)

# Demostración segura de remove(): solo un archivo nuevo de laboratorio.
temporal = os.path.join(carpeta, "borrar_demo.tmp")
try:
    with open(temporal, "x", encoding="utf-8") as f:
        f.write("Prueba")
    os.remove(temporal)
except FileExistsError:
    print("El archivo temporal ya existía; no se borra")

