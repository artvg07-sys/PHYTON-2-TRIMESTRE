# EJERCICIOS PROPUESTOS — REGEX (sin resolver)
# 1. Pide una IP y usa re.search() con ^ y $ para validar su formato IPv4.
#    Muestra IP VÁLIDA o IP NO VÁLIDA. No uses ipaddress.
#    Esta práctica solo comprueba formato, no octetos entre 0 y 255.
# TODO 1
#
# 2. Lee auth.log (incluido) con with open() y usa re.findall()
#    para mostrar las IP de todos los intentos de conexión.
# TODO 2
#
# 3. Con el mismo auth.log, extrae solo los accesos Failed password.
#    Usa grupos de captura y devuelve una lista de tuplas (usuario, ip).
#    Ten en cuenta que algunas líneas incluyen "invalid user".
#    Resultado esperado: [('guest', '10.0.0.2'), ('admin', '8.8.8.8')]
# TODO 3

