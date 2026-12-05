# Programa: Fundamentos de Programacion
# Nombre: Nayhareth Juliana Melendez Rodriguez
# Fase 5 - Evaluación Final POA
# Problema 1: Evaluación del nivel de compromiso de sesiones de clientes.


# Funcion para clasificar el nivel de compromiso
def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        clasificacion = "Alto"

    elif duracion < 60 or clics < 3:
        clasificacion = "Bajo"

    else:
        clasificacion = "Medio"

    return clasificacion


# Matriz con los datos de las sesiones
# [ID del cliente, duracion en segundos, numero de clics]

sesiones = [
    [101, 200, 10],
    [102, 45, 5],
    [103, 90, 2],
    [104, 120, 6],
    [105, 240, 12],
    [106, 180, 9]
]


# Mostrar el informe de resultados
print("==========================================")
print(" INFORME DE COMPROMISO DE LOS CLIENTES")
print("==========================================")

# Recorrer la matriz utilizando un ciclo for
for sesion in sesiones:

    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    # Llamar a la funcion de clasificacion
    clasificacion = clasificar_compromiso(duracion, clics)

    # Mostrar los resultados
    print("Cliente:", id_cliente,
          "- Clasificacion:", clasificacion)

print("==========================================")
print("Fin del programa")
