from funciones import menu, leer_opcion, copias_genero, agregar_libro, validar_multa_m, validar_multa_maxima, busqueda_multa, buscar_codigo, eliminar_libro

Diccionario_libros = []
Diccionario_prestamos = []

salir = False
while not salir:
    try:
        menu()
        opcion = leer_opcion()

        if opcion == 1:
            genero = input("ingrese el genero literario: ").strip().lower()
            copias_genero(Diccionario_libros, genero)

        elif opcion == 2:
            if len(Diccionario_libros) == 0:
                print("lista vacia")
            else:
                validar_limites = False
                while not validar_limites:
                    try:
                        validado = False
                        while not validado:
                            multa_min = int(input("ingrese el minimo de multa: "))
                            validado = validar_multa_m(multa_min)
                            if validado == False:
                                print("error debe ser un numero mayor o igual a cero")



                        validado = False
                        while not validado:
                            multa_max = int(input("ingrese el maximo de multa: "))
                            validado = validar_multa_maxima(multa_max)
                            if validado == False:
                                print("error debe ser un numero mayor o igual a cero")

                        
                        
                        busqueda_multa(Diccionario_prestamos, multa_min, multa_max)
                    except ValueError:
                        print("valor ingresado no valido")



        elif opcion == 3:
            if len(Diccionario_libros) == 0 or len(Diccionario_prestamos) == 0:
                print("listas vacias")
            else:
                salir_actualizar = False
                while not salir_actualizar:
                    codigo_a_buscar = input("ingrese el codigo de la multa: ")
                    indice = buscar_codigo(Diccionario_prestamos, codigo_a_buscar)

                    if indice == -1:
                        print("codigo no encontrado")
                    else:
                        validado = False
                        while not validado:
                            try:
                                nueva_multa = int(input("ingrese la nueva multa: "))
                                Diccionario_libros[indice]["precio multa"] = nueva_multa
                                validado = True
                                salir_actualizar = True
                                print("actualizada")
                            except ValueError:
                                print("valor ingresado no valido")
        elif opcion == 4:
            
            agregar_libro(Diccionario_libros, Diccionario_prestamos)

        elif opcion == 5:
            if len(Diccionario_libros) == 0 or len(Diccionario_prestamos) == 0:
                print("listas vacias")
            else:
                codigo_a_buscar = input("ingrese el codigo de la multa: ")
                indice = buscar_codigo(Diccionario_prestamos, codigo_a_buscar)
                eliminar_libro(Diccionario_libros, Diccionario_prestamos, indice)

                


              
                
        elif opcion == 6:
            salir =True
            print("Programa finalizado")
        
    except ValueError:
        print("valor ingresado no valido")