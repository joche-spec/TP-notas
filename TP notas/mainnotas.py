from notas import*

notas = []
opcion = ""

while opcion != "7":

    print("\nsistema notas:")
    print("1. Agregar nota")
    print("2. Ver notas")
    print("3. Calcular promedio")
    print("4. Buscar nota mayor")
    print("5. Calcular media")
    print("6. Ver solamente notas impares")
    print("7. Salir")

    opcion = input("Seleccione una opcion: ")

    if opcion == "1":
        nota = float(input("Ingrese una nota: "))
        notas.append(nota)
        print("Nota agregada correctamente.")

    elif opcion == "2":
        ver_notas(notas)

    elif opcion == "3":
        promedio = calcular_promedio(notas)

        if promedio == None:
            print("No hay notas cargadas.")
        else:
            print("El promedio es:", promedio)

    elif opcion == "4":
        mayor = buscar_nota_mayor(notas)

        if mayor == None:
            print("No hay notas cargadas.")
        else:
            print("La nota mayor es:", mayor)

    elif opcion == "5":
        media = calcular_media(notas)

        if media == None:
            print("No hay notas cargadas.")
        else:
            print("La media es:", media)

    elif opcion == "6":
        impares = obtener_notas_impares(notas)
        ver_notas(impares)

    elif opcion == "7":
        print("programa finalizado")

    else:
        print("Opcion incorrecta.")
