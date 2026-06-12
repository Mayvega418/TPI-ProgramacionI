opcion = ""

import csv

# FUNCIÓN PARA ACTUALIZAR DATOS DE UN PAIS
def modifica_pais():

    buscar_pais = input("Ingrese el país que desea actualizar: ")

    actualizar = False
    datos = []

    # Leer CSV
    with open("paises.csv", "r", encoding="utf-8") as archivo:

        lector = csv.reader(archivo)

        encabezado = next(lector)
        datos.append(encabezado)

        for fila in lector:

            # Comparo en minúsculas
            if fila[0].lower() == buscar_pais.lower():

                print("País encontrado")

                valor = input(
                    "Ingrese 1 para modificar población o 2 para superficie: "
                )

                # VALIDAR OPCIÓN
                while valor not in ["1", "2"]:

                    print("Opción inválida ❌")
                    valor = input(
                        "Ingrese 1 para modificar población o 2 para superficie: "
                    )

                # MODIFICAR POBLACIÓN
                if valor == "1":
                    
                    poblacion_new = input("Ingrese nueva población: ")

                    while not poblacion_new.isdigit():

                        print("Debe ingresar solo números")
                        poblacion_new = input("Ingrese nueva población: ")
                    #REEMPLAZA EL VALOR VIEJO POR EL NUEVO
                    fila[1] = poblacion_new

                # MODIFICAR SUPERFICIE
                elif valor == "2":

                    superficie_new = input("Ingrese nueva superficie: ")

                    while not superficie_new.isdigit():

                        print("Debe ingresar solo números")
                        superficie_new = input("Ingrese nueva superficie: ")

                    fila[2] = superficie_new

                actualizar = True

            # GUARDAR TODAS LAS FILAS
            datos.append(fila)

    # Reescribir CSV
    with open("paises.csv", "w", newline="", encoding="utf-8") as archivo:

        escritor = csv.writer(archivo)
        escritor.writerows(datos)

    if actualizar:
        print("Datos actualizados correctamente ✅")
    else:
        print("País no encontrado ❌")

def buscar_pais():

    encontrado = False
    buscar = input("Ingrese el país que desea buscar: ")

    with open("paises.csv", "r", encoding="utf-8") as archivo:

        lector = csv.reader(archivo)

        # SALTAR ENCABEZADO
        next(lector)

        for fila in lector:

            # CREO EL DICCIONARIO DEL PAÍS
            pais = {
                "nombre": fila[0],
                "poblacion": fila[1],
                "superficie": fila[2],
                "continente": fila[3]
            }

            # BUSQUEDA PARCIAL O EXACTA
            if buscar.lower() in pais["nombre"].lower():

                print("País encontrado ✅")
                print(f"País: {pais['nombre']}")
                print(f"Población: {pais['poblacion']}")
                print(f"Superficie: {pais['superficie']}")
                print(f"Continente: {pais['continente']}")

                encontrado = True

    if not encontrado:
        print("País no encontrado ❌")
 
 #ESTA FUNCION LA USO PARA MOSTRAR LOS DATOS DE SALIDA EN UN TABLA MAS PROLIJA
def tabla():

    print("\n{:<15} {:<15} {:<15}".format(
        "PAIS",
        "POBLACION",
        "SUPERFICIE"
    ))

    print("-" * 50)

#LA USO PARA OPCION 4 DEL MENU PRINCIPAL
def filtrar_rango(columna):
    
    encontrado = False

    rango1 = input("Ingrese el primer rango por el que desea filtrar: ")
    
    while not rango1.isdigit():
            print("El rango debe ser un número")
            rango1 = input("Ingrese el primer rango por el que desea filtrar: ")

    rango1 = int(rango1)

    rango2 = input("Ingrese el segundo rango por el que desea filtrar: ")

    while not rango2.isdigit():
            print("El rango debe ser un número")
            rango2 = input("Ingrese el segundo rango por el que desea filtrar: ")

    rango2 = int(rango2)

    with open("paises.csv", "r", encoding="utf-8") as archivo:

        lector = csv.reader(archivo)
            
        tabla()

        print("-" * 50)

        #EL NEXT LO USE PORQUE EN CASO QUE NO ENCUENTRA EL RANGO NO SALE POR EL IF NOT PORQUE COMIENZA A LEER EN EL ENCABEZADO
        #ESTO LO QUE HACE, DESCARTA LA FILA Y SIGUE A LA OTRA
        next(lector)
        for fila in lector:

            #ACA CONVIERTO LOS RANGOS ANTES PEDIDOS EN ENTERO
            valor = int(fila[columna])

            if valor >= rango1 and valor <= rango2:
                
                print("{:<15} {:<15} {:<15}".format(
                        fila[0],
                        fila[1],
                        fila[2]
                    ))
                    
                encontrado = True

        if not encontrado:
            print("No se encontraron en ese rango ❌")

def filtrar():

    #USO DE BANDERA
    encontrado = False

    print("\n--- FILTRAR POR ---")
    print("1. continente")
    print("2. Población")
    print("3. Superficie")

    opcion = input("Ingrese un numero: ")

    if opcion == "1":

        buscar = input("Ingrese el continente por que el que desea filtrar: ")

        # IMPRIMO EL CONTINENTE QUE VOY A FILTRAR
        print(f"Paises del continente: {buscar} ")

        with open("paises.csv", "r", encoding="utf-8") as archivo:

            lector = csv.reader(archivo)
            
            #LLAMO A LA FUNCION TABLA
            tabla()

            print("-" * 50)

            next(lector)

            for fila in lector:
             
                #lo use de esta manera para buscar todo lo que sea igual a la fila 3 que es el continente
                if fila[3].lower() == buscar.lower():

                    print("{:<15} {:<15} {:<15}".format(
                        fila[0],
                        fila[1],
                        fila[2]
                    ))
            
                    encontrado = True

        # ESTE IF VA FUERA DEL FOR PORQUE SINO ME DA ERROR
        if not encontrado:
            print("No se encontraron paises para ese continente ❌")
        
    elif opcion == "2":   

        filtrar_rango(1)
       
    elif opcion == "3": 

        filtrar_rango(2)
    else:

        print("Opción inválida. Elija del 1 al 3 ❌")
        return

def ordenar():

    datos = []

    print("\n--- ORDENAR PAISES POR ---")
    print("1. Nombre")
    print("2. Población")
    print("3. Superficie")

    opcion = input("Ingrese un numero: ")

    with open("paises.csv", "r", encoding="utf-8") as archivo:

            lector = csv.reader(archivo)

            next(lector)

            for fila in lector:
                datos.append(fila)

    if opcion == "1":
        #EL KEY SE USA PARA DECIRLE POR QUÉ COLUMNA ORDENAR EN EL PRIMER CASO X LA COLUMNA 0
        #lambda LO SE USA PARA DEFINIR FUNCIONES CORTAS, EN ESTE CASO X RECIBE UN VALOR, EL DE LA FILA DEL ARCHIVO
        ordenados = sorted(datos, key=lambda x: x[0])

    elif opcion == "2":

        ordenados = sorted(datos, key=lambda x: int(x[1]))

    elif opcion == "3":

        print("\n--- INGRESE COMO DESEA ORDENAR: ---")
        print("1. Ascendente")
        print("2. Descendente")

        orden = input("Seleccione orden: ")

        #ordenados = sorted(datos,key=lambda x: int(x[2]))
        
        if orden == "1":
            #ACA EL ORDENAMIENTO ES EL NORMAL, OSEA ASCENDENTE, SE CONVIERTE A ENTERO
            ordenados = sorted(datos,key=lambda x: int(x[2]))

        elif orden == "2":
            #REVERSE SE USA PARA INVERTIR EL ORDEN DE ORDENAMIENTO
            ordenados = sorted(datos,key=lambda x: int(x[2]),reverse=True)

        else:
            print("Opción inválida ❌")
            return
    else:

        print("Opción inválida. Elija del 1 al 3 ❌")
        return
    
    tabla()

    for fila in ordenados:

        print("{:<15} {:<15} {:<15}".format(
            fila[0],
            fila[1],
            fila[2]
        ))
    
def estadisticas():

    import statistics

    poblacion = []
    superficie = []
    continentes = []
    datos = []

    with open("paises.csv", "r", encoding="utf-8") as archivo:

        lector = csv.reader(archivo)

        next(lector)

        for fila in lector:
            datos.append(fila)
            poblacion.append(int(fila[1]))
            superficie.append(float(fila[2]))
            continentes.append(fila[3])
    
    print("\n--- INDIQUE QUE ESTADISTICAS DESEA VER ---")
    print("1. País con mayor y menor población ")
    print("2. Promedio de población")
    print("3. Promedio de superficie")
    print("4. Cantidad de países por continente")
    
    opcion = input("Ingrese un numero: ")

    if opcion == "1":
        
        mayor = max(datos, key=lambda x: int(x[1]))
        menor = min(datos, key=lambda x: int(x[1]))

        print("País con mayor población:", mayor[0], mayor[1])
        print("País con menor población:", menor[0], menor[1])


    elif opcion == "2":
        
        print("Promedio por población:", statistics.mean(poblacion))

    elif opcion == "3":

        print("Promedio por superficie:", statistics.mean(superficie))
    
    elif opcion == "4":
        
        cantidad = {}

        for continente in continentes:

            if continente in cantidad:
                cantidad[continente] += 1

            else:
                cantidad[continente] = 1

        print("\nCantidad de países por continente:\n")

        for continente, total in cantidad.items():

            print(continente, ":", total)

    else:

        print("Opción inválida. Elija del 1 al 4 ❌")
        return
             
while opcion != "7":
    print("\n--- MENÚ ---")
    print("1. ➕ AGREGAR PAIS")
    print("2. 🔄 ACTUALIZAR DATOS DE POBLACION Y SUPERFICIE")
    print("3. 🔍 BUSCAR UN PAIS")
    print("4. 🗂️ FILTRAR PAISES")
    print("5. ↕️ ORDENAR PAISES")
    print("6. 📊 MOSTRAR ESTADISTICAS")
    print("7. 🚪 CERRAR SISTEMA")

    opcion = input("Elija una opción: ")

    if opcion == "1":

        pais = input("Ingrese el país: ")
        
        #VALIDO QUE SOLO LETRAS EN EL PAIS Y EL REPLACE PARA QUE ME PERMITA ESPACIOS
        while not pais.replace(" ", "").isalpha():
            print("Ingrese solo letras")
            pais = input("Ingrese el país: ")

        poblacion = input("Ingrese población: ")

        while not poblacion.isdigit():
            print("La población debe ser un número")
            poblacion = input("Ingrese población: ")

        superficie = input("Ingrese superficie: ")

        while not superficie.isdigit():
            print("La superficie debe ser un número")
            superficie = input("Ingrese superficie: ")

        continente = input("Ingrese el continente: ")

        while not continente.replace(" ", "").isalpha():
            print("Ingrese solo letras")
            continente = input("Ingrese el continente: ")

        # VALIDAR SI YA EXISTE
        duplicado = False

        #OPEN PARA ABRIR EL ACHIVO (NOMBRE DEL ARCHIVO, a ES PARA MODO APPEND)
        #NEWLINES ES PARA EVITAR LINEAS EN BLANCO INNECESARIAS
        #encoding="utf-8" PERMITE GUARDAR CARACTERES ESPECIALES
        with open("paises.csv", "r", encoding="utf-8") as archivo:

            lector = csv.reader(archivo)

            next(lector)

            for fila in lector:

                if fila[0].lower() == pais.lower():
                    duplicado = True
                    break

        if duplicado:
            print("Ese país ya existe ❌")

        else:
            with open("paises.csv", "a", newline="", encoding="utf-8") as archivo:
                escritor = csv.writer(archivo)

                #WRITEROW PARA GUARDAR EN EXCEL
                escritor.writerow([pais, poblacion, superficie, continente])

            print("Se guardaron los datos correctamente ✅")
    
    elif opcion == "2":

        modifica_pais()

    elif opcion == "3":

        buscar_pais()

    elif opcion == "4":

        filtrar()
    
    elif opcion == "5":

        ordenar()

    elif opcion == "6":

        estadisticas()

    elif opcion == "7":
        print("Cerrar sistema... 🔚 ")
        break

    else:
        print("Opción inválida. Elija del 1 al 7 ❌")