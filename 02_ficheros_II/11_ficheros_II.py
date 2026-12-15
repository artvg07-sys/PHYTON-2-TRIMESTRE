# 6. os.system(): ejecuta una cadena mediante la shell.
# Es un ejemplo histórico del temario; se recomienda subprocess.run().
# No concatenes entradas de usuarios con comandos de shell.
import os

ip = "8.8.8.8"
if os.name == "nt":
    comando = f"ping -n 4 {ip}"
else:
    comando = f"ping -c 4 {ip}"
estado = os.system(comando)
print(f"Estado devuelto por os.system: {estado}")

