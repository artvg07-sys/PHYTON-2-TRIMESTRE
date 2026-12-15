# 6. Patrón de cuatro grupos de 1 a 3 dígitos separados por puntos.
# Detecta forma de IPv4, no valida que los octetos sean 0-255.
import re

texto = "Hosts: 192.168.20.1, 10.0.0.1, 8.8.8.8 y 999.999.999.999"
patron = r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}"
ips = re.findall(patron, texto)
for ip in ips:
    print(ip)

