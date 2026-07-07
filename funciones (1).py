def menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Copias por género")
    print("2. Búsqueda de libros por rango de multa")
    print("3. Actualizar multa de libro")
    print("4. Agregar libro")
    print("5. Eliminar libro")
    print("6. Salir")
    print("=====================================")


def leer_opcion():
    validado = False
    while not validado:
        try:
            opcion = int(input("ingrese un opcion: "))
            if opcion <= 0 or opcion >= 7:
                print("Debe seleccionar una opción válida")
            else:
                validado = True
        except ValueError:
            print("Debe seleccionar una opción válida")

    return opcion


def copias_genero(Diccionario_libros, genero):
    cantidad = 0
    for i in Diccionario_libros:
        if i["genero"] == genero:
            cantidad = +1
            

    print(f"la cantidad de copias es de: {cantidad}")

def validar_codigo(codigo):
    if len(codigo.strip()) == 0:
        validado = False
    else:
        validado = True

    return validado


def validar_titulo(titulo):
    if len(titulo.strip()) == 0:
        validado = False
    else:
        validado = True

    return validado

def validar_autor(autor):
    if len(autor.strip()) == 0:
        validado = False
    else:
        validado = True

    return validado

def validar_genero(genero):
    if len(genero.strip()) == 0:
        validado = False
    else:
        validado = True

    return validado

def validar_año(año):
    if año <=0:
        validado = False
    else:
        validado = True

    
    return validado


def validar_editorial(editorial):
    if len(editorial.strip()) == 0:
        validado = False
    else:
        validado = True

    return validado


def validar_precio_multa(precio_multa):
    if precio_multa <= 0:
        validado = False
    else:
        validado = True

    return validado

def validar_copias(copias_disponible):
    if copias_disponible < 0:
        validado = False
    else:
        validado = True
    
    return validado

def agregar_libro(Diccionario_libros, Diccionario_prestamos):
    validado = False
    while not validado:
        codigo = input("agrege el codigo del libro: ")
        validado = validar_codigo(codigo)
        if validado == False:
            print("error, validadar_titulo")

    validado = False
    while not validado:
        titulo = input("ingrese el titulo del libro: ").lower().strip()
        validado = validar_titulo(titulo)
        if validado == False:
            print("error, No vacío ni solo espacios en blanco")


    validado = False
    while not validado:
        autor = input("ingrese el autor del libro: ")
        validado = validar_autor(autor)
        if validado == False:
            print("error, no vacios ni espacios en blanco")

    validado = False
    while not validado:
        genero = input("ingrese el genero del libro: ")
        validado = validar_genero(genero)
        if validado == False:
            print("error, no vacios ni espacios en blanco")


    validado = False
    while not validado:
        try:
            año = int(input("ingrese el año del libro: "))
            validado = validar_año(año)
            if validado == False:
                print("error, año ingresado debe ser mayor que cero")


        except ValueError:
            print("valor ingresada no valida")

    validado = False
    while not validado:
        editorial = input("ingrese el editorial: ")
        validado = validar_editorial(editorial)
        if validado == False:
            print("error, no vacios ni espacios en blanco")


    validado = False
    while not validado:
        es_novedad = input("es novedad s/n").lower().strip()
        if es_novedad == "s":
            es_novedad = True
            validado = True
        elif es_novedad == "n":
            es_novedad = False
            validado = True
        else:
            print("error, debe ser s o n")


    validado = False
    while not validado:
        try:
            precio_multa = int(input("ingrese el precio de la multa: "))
            validado = validar_precio_multa(precio_multa)
            if validado == False:
                print("debe ser un numero entero mayor a 0")
        except ValueError:
            print("valor ingresado no valido, debe ser un numero entero mayor a 0")

    validado = False
    while not validado:
        try:
            copias_disponible = int(input("ingrese la cantidad de copias disponible: "))
            validado = validar_copias(copias_disponible)
            if validado == False:
                print("debe ser un numero entero mayor a 0")
        except ValueError:
            print("valor ingresado no valido, debe ser un numero entero mayor a 0")


    agregar_prestamos = {
        "codigo":codigo,
        "precio multa": precio_multa,
        "copias disponibles": copias_disponible
    }

    agregar_libros_nuevo = {
        "codigo":codigo,
        "titulo": titulo,
        "autor": autor,
        "genero": genero,
        "año": año,
        "editorial": editorial,
        "es novedad": es_novedad
    }

    Diccionario_prestamos.append(agregar_prestamos)
    Diccionario_libros.append(agregar_libros_nuevo)

def validar_multa_m(multa_min):
    if multa_min < 0:
        validado = False
    else:
        validado = True
    
    return validado


def validar_multa_maxima(multa_max):
    if multa_max < 0:
        validado = False
    else:
        validado = True

    return validado


def busqueda_multa(Diccionario_prestamos,multa_min, multa_max):
    for i in Diccionario_prestamos:
        if i["precio multa"] >= multa_min and i["precio multa"] <= multa_max:
            print(f"{i}")

def buscar_codigo(Diccionario_prestamos, codigo_a_buscar):
    for indice in range(len(Diccionario_prestamos)):
        if Diccionario_prestamos[indice]["codigo"] == codigo_a_buscar:
            return indice
        
    return -1


def eliminar_libro(Diccionario_libros, Diccionario_prestamos, indice):
    if indice == -1:
        print("no encontrado")
    else:
        Diccionario_libros.pop(indice)
        Diccionario_prestamos.pop(indice)
        print("eliminado")

