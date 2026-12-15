# 4. Busca un código de error de exactamente tres dígitos entre corchetes.
# \[ y \] representan los corchetes literales, no conjuntos.
import re

texto = "INFO OK. ERROR [502] Web. ERROR [404] Ruta."
patron = r"ERROR \[\d{3}\]"
resultado = re.search(patron, texto)
if resultado:
    print(resultado.group())

