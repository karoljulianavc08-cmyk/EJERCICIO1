print("Holaaaa, bienvenida al sistema de calificaciones ")

# Esta variable sirve para repetir el programa
continuar = "si"

# Mientras el usuario escriba "si", el programa sigue
while continuar == "si":

    # Pedimos el nombre del estudiante
    nombre = input("Ingrese el nombre del estudiante: ")

    # Pedimos las 5 notas por separado
    nota1 = float(input("Ingrese la nota 1: "))
    nota2 = float(input("Ingrese la nota 2: "))
    nota3 = float(input("Ingrese la nota 3: "))
    nota4 = float(input("Ingrese la nota 4: "))
    nota5 = float(input("Ingrese la nota 5: "))

    # Calculamos el promedio
    promedio = (nota1 + nota2 + nota3 + nota4 + nota5) / 5