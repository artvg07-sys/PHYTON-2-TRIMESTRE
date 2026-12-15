# 3. load_dotenv() incorpora variables del fichero al entorno del proceso.
# Por defecto no sobrescribe las que ya existen.
# A diferencia de dotenv_values(), permite consultarlas con os.environ.get().
import os
from dotenv import load_dotenv

load_dotenv(".env")
print(os.environ.get("APP_MODE", "desarrollo"))
print(os.environ.get("DATABASE_URL"))
print("TOKEN configurado:", bool(os.environ.get("TOKEN")))

