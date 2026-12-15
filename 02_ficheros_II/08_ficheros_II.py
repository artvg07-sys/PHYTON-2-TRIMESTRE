# 4. listdir() devuelve una lista con los nombres de un directorio.
# "." es el directorio de trabajo actual.
import os

ruta = "."
try:
    nombres = os.listdir(ruta)
    print(type(nombres), nombres)
    for nombre in nombres:
        print(nombre)
except FileNotFoundError:
    print("La ruta no existe")
except NotADirectoryError:
    print("La ruta no es una carpeta")

