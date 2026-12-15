# 9. fullmatch() exige que toda la cadena cumpla el patrón.
# (?:...) agrupa sin capturar. ^ y $ también sirven como anclas.
# Esto verifica el formato de IPv4, no sus valores numéricos.
import re

ip = input("IP: ")
patron = r"\d{1,3}(?:\.\d{1,3}){3}"
if re.fullmatch(patron, ip):
    print("Formato IPv4 correcto")
else:
    print("Formato incorrecto")

