# 6. subprocess.run(): recibe una lista de argumentos, sin shell por defecto.
# returncode == 0 indica éxito; capture_output y text permiten leer stdout.
import os
import subprocess

ip = "8.8.8.8"
opcion = "-n" if os.name == "nt" else "-c"
comando = ["ping", opcion, "4", ip]
try:
    resultado = subprocess.run(comando, capture_output=True, text=True, timeout=20)
    print(resultado.stdout)
    if resultado.returncode == 0:
        print("El host responde")
    else:
        print("Ping sin éxito")
        print(resultado.stderr)
except (FileNotFoundError, subprocess.TimeoutExpired) as e:
    print(f"No se pudo ejecutar el ping: {e}")

