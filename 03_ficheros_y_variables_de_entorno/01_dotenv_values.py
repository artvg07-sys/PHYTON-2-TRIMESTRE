# 1. dotenv_values() lee un fichero .env y devuelve un diccionario.
# Preparación en Linux:
# python3 -m venv .venv
# source .venv/bin/activate
# pip install -r requirements.txt
# cp .env.example .env
# Usa valores ficticios y no muestres secretos reales.
from dotenv import dotenv_values

config = dotenv_values(".env")
print(config.get("DATABASE_URL"))
print("TOKEN configurado:", bool(config.get("TOKEN")))

