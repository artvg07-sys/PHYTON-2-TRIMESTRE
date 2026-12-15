# 3.1 Escritura de ficheros
# Los datos de la RAM desaparecen al terminar el programa; un fichero los conserva.
# open(ruta, modo): r lee, w crea o sobrescribe, a añade al final.
# Abrimos, escribimos y cerramos. \n separa las líneas.
# Ejecuta este ejemplo primero: crea config.ini en el directorio actual.
fichero = open("config.ini", "w", encoding="utf-8")
fichero.write("hostname=servidor-web-01\n")
fichero.write("ip=192.168.1.100\n")
fichero.write("admin=root\n")
fichero.close()
print("Configuración guardada")

