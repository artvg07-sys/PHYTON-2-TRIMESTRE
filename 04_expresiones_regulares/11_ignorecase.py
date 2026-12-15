# 11. re.IGNORECASE (re.I) ignora diferencias de mayúsculas y minúsculas.
import re

texto = "Error al iniciar el servicio"
if re.search(r"ERROR", texto, re.IGNORECASE):
    print("Error encontrado")

