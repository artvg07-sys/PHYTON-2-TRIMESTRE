# 5. findall() devuelve todas las coincidencias en una lista (o [] si no hay).
import re

texto = "ERROR [502] Web. ERROR [404] Ruta."
codigos = re.findall(r"ERROR \[\d{3}\]", texto)
print(codigos)
print(f"Total: {len(codigos)}")

