# 1. Las cadenas raw (r delante de las comillas) conservan las barras
# invertidas para que el motor de expresiones regulares las interprete.
normal = "uno\ndos"
cruda = r"uno\ndos"
print(normal)
print(cruda)
patron = r"\d+"
print(patron)

