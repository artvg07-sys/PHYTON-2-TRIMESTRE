# 3.3 Append: a añade al final sin eliminar las líneas anteriores.
# Si el archivo no existe lo crea. Si repites el script, añade otra línea.
fichero = open("config.ini", "a", encoding="utf-8")
fichero.write("puerto=80\n")
fichero.close()
print("Puerto añadido")

