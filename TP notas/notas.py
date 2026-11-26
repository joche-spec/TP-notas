def ver_notas(notas):
    if len(notas) == 0:
        print("No hay notas cargadas.")
    else:
        print("lista de notas")
        numero = 1
        for nota in notas:
            print("Nota", numero, ":", nota)
            numero = numero + 1


def calcular_promedio(notas):
    if len(notas) == 0:
        return None

    total = 0
    cantidad = 0

    for nota in notas:
        total = total + nota
        cantidad = cantidad + 1

    return total / cantidad


def buscar_nota_mayor(notas):
    if len(notas) == 0:
        return None

    mayor = notas[0]

    for nota in notas:
        if nota > mayor:
            mayor = nota

    return mayor


def calcular_media(notas):
    return calcular_promedio(notas)


def obtener_notas_impares(notas):
    impares = []

    for nota in notas:
        if nota % 2 == 1:
            impares.append(nota)

    return impares
