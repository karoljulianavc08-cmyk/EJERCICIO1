print("Holaaaa, bienvenida al sistema de calificaciones ")

# Esta variable sirve para repetir el programa
continuar = "si"

# Mientras el usuario escriba "si", el programa sigue
while continuar == "si":

    # Pedimos el nombre del estudiante
    nombre = input("Ingrese el nombre del estudiante: ")

    # Pedimos las 5 notas por separado
    notas1 = float(input("Ingrese la nota 1: "))
    notas2 = float(input("Ingrese la nota 2: "))
    notas3 = float(input("Ingrese la nota 3: "))
    notas4 = float(input("Ingrese la nota 4: "))
    notas5 = float(input("Ingrese la nota 5: "))

    # Calculamos el promedio
    promedio = (notas1 + notas2 + notas3 + notas4 + notas5) / 5

    # Mostramos las notas usando un for
    print("Las notas ingresadas fueron:")

    lista_notas = [notas1, notas2, notas3, notas4, notas5]

    for nota in lista_notas:
        print(nota)

    # Mostramos el promedio
    print("El promedio final es:", promedio)

    if promedio >= 4.5:
        print(nombre, "tiene un rendimiento Excelente ")

    elif promedio >= 3.0:
        print(nombre, "Aprobó la materia ")

    else:
        print(nombre, "Reprobó la materia ")

     # Preguntamos si desea continuar
    continuar = input("¿Desea evaluar otro estudiante? (si/no): ")

print("Gracias por usar el programa ")