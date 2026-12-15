# 4. with open(): cierra automáticamente el fichero al salir del bloque,
# incluso si hay una excepción. Es la forma habitual recomendada.
# try/except permite informar de un fichero que no existe.
FICHERO = "config.ini"
try:
    with open(FICHERO, "r", encoding="utf-8") as f:
        contenido = f.read()
    print(contenido)
except FileNotFoundError:
    print(f"No existe {FICHERO}")
# Prueba a cambiar temporalmente el nombre de FICHERO para ver el except.

