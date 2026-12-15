# 3. isfile() comprueba si la ruta es un fichero; isdir() si es directorio.
import os

ruta = input("Introduce una ruta: ")
if not os.path.exists(ruta):
    print("La ruta no existe")
elif os.path.isfile(ruta):
    print("Es un fichero")
elif os.path.isdir(ruta):
    print("Es un directorio")
else:
    print("Es otro tipo de elemento")

