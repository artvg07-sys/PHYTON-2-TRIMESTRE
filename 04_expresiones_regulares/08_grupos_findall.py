# 8. findall() con un grupo devuelve sus contenidos.
# Con dos o más grupos devuelve una lista de tuplas.
import re

texto = "usuario=operador estado=ok\nusuario=invitado estado=error"
print(re.findall(r"usuario=(\w+)", texto))
print(re.findall(r"usuario=(\w+) estado=(\w+)", texto))

