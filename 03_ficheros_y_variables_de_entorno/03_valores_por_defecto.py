# get() devuelve None si falta una clave, o el valor por defecto indicado.
# os.environ["CLAVE"] lanza KeyError si no existe.
# os.getenv() es otra forma de consultar una variable de entorno.
import os

print(os.environ.get("APP_MODE", "desarrollo"))
print(os.getenv("DATABASE_URL", "sqlite:///local.sqlite"))
try:
    print(os.environ["APP_MODE"])
except KeyError:
    print("APP_MODE no está definida")

