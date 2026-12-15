# 2. os.environ permite acceder a variables del entorno del proceso.
# En Linux prueba: export APP_MODE=produccion
# Luego ejecuta este script. export afecta a la shell y a sus procesos hijos.
import os

print(os.environ.get("SHELL"))
print(os.environ.get("USER"))
print(os.environ.get("APP_MODE"))
print("TOKEN configurado:", bool(os.environ.get("TOKEN")))

