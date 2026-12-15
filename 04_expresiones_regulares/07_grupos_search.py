# 7. Los paréntesis crean un grupo de captura.
# group(0): coincidencia completa; group(1): primer grupo.
import re

texto = "Estado: ERROR, Usuario: operador, Servicio: SSH"
resultado = re.search(r"Usuario:\s*(\w+)", texto)
if resultado:
    print(resultado.group(0))
    print(resultado.group(1))

