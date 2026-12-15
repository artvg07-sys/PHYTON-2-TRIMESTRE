# EJERCICIOS PROPUESTOS — ENTORNO (creados para practicar; sin soluciones)
# Trabaja con .env.example copiado a .env. Nunca uses contraseñas reales.
#
# 1. Añade HOST y PORT de prueba a .env. Lee ambos con dotenv_values(),
#    convierte PORT a entero e imprime los valores.
# TODO 1
#
# 2. Exporta APP_MODE desde la terminal. Léelo con os.environ.get();
#    si no está definido, devuelve "desarrollo". Prueba con y sin export.
# TODO 2
#
# 3. Consulta una variable obligatoria con os.environ["APP_MODE"] y
#    controla KeyError con try/except.
# TODO 3
#
# 4. Carga .env con load_dotenv(), consulta APP_MODE y DATABASE_URL,
#    e indica si existe TOKEN sin mostrar su contenido. Prueba si export
#    APP_MODE=produccion tiene prioridad sobre el valor del fichero.
# TODO 4

