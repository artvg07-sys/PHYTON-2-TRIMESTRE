# 10. ipaddress es un módulo estándar para validar IPs realmente.
# ip_address() acepta IPv4 e IPv6; IPv4Address() solo IPv4.
import ipaddress

ip = input("Introduce una IPv4 o IPv6: ")
try:
    direccion = ipaddress.ip_address(ip)
    print(f"IP válida: {direccion}")
except ValueError:
    print("IP no válida")

