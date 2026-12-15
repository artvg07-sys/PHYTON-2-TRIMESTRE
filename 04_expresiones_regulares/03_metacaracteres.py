# 3. Metacaracteres:
# . cualquier carácter salvo salto de línea (normalmente)
# \d dígito; \w letra, dígito o _; \s espacio en blanco
# + una o más veces; * cero o más; ? cero o una
# {n} exactamente n; {n,m} entre n y m; ^ inicio; $ final
# [abc] conjunto; [a-z] rango; (...) captura; | alternativa
# \. punto literal; \[ corchete literal.
import re

texto = "ERROR 404 INFO 200 WARN 50"
print(re.findall(r"\d{3}", texto))
print(re.findall(r"ERROR|WARN", texto))
print(re.findall(r"[A-Z]+", texto))

