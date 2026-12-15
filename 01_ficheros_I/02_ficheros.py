# 3.2 Lectura: r requiere que el fichero exista (ejecuta antes 01).
# read() devuelve todo el contenido como una cadena; close() libera el recurso.
fichero = open("config.ini", "r", encoding="utf-8")
contenido = fichero.read()
fichero.close()
print(contenido)

