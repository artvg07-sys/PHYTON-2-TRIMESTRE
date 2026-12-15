# 2. re.search() devuelve la primera coincidencia (Match) o None.
# group() devuelve el texto encontrado.
import re

texto = "INFO Inicio. ERROR Disco lleno."
resultado = re.search(r"ERROR", texto)
if resultado:
    print(resultado.group())
else:
    print("No encontrado")

