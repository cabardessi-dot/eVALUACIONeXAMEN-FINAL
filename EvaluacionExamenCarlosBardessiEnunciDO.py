#EVALUACIONexamenfinalpythonCarlosBardessi

peliculas = {
    'P101': ['Luz de Otoño', 'drama', 110, 'B', 'Español', False], 
    'P102': ['Noche Neón', 'acción', 125, 'C', 'Ingles', True],
    'P103': ['Planeta Agua', 'documental', 90, 'A', 'Español', False], 
    'P104': ['Risa Total', 'comedia', 105, 'A', 'Español', True],
    'P105': ['Código Zero', 'thriller', 118, 'C', 'Ingles', True], 
    'P106': ['Viaje Lunar', 'ciencia ficción', 132, 'B', 'Ingles', False]
}

cartelera = {
    'P101': [5990, 40], 'P102': [7990, 0], 'P103': [4990, 25], 
    'P104': [6990, 12], 'P105': [8990, 8], 'P106': [7490, 3]
}

while True:
    print("Bienvenido")
    print(" Menu del cine Max")
    print("1) Cupos por género")
    print("2)Búsqueda por precio")
    print("3) Actualizar precio")
    print("4)Agregar película")
    print("5)Eliminar película")
    print("6) Salir del menu")
    print("Que tenga una buena tarde de cine")
    
    x = input("Selecciona una opción (1-6):")
    
    if x == "1":
        genero1 = input("Ingrese género a consultar: ")
        genero2 = genero1.replace(" ", "")
        genero3 = genero2.upper()
        
        totaldecuposdisponibles = 0
        for codigodepeli in peliculas:
            datos_peli = peliculas[codigodepeli]
            generopeliculon = datos_peli[1]
            generopeliculon2 = generopeliculon.replace(" ", "")
            generopeliculon3 = generopeliculon2.upper()
            
            if generopeliculon3 == genero3:
                datosdelacartel = cartelera[codigodepeli]
                cupos = datosdelacartel[1]
                totaldecuposdisponibles = totaldecuposdisponibles + cupos
                
        print("El total de cupos disponibles es ")
        print(totaldecuposdisponibles)
        
    elif x == "2":
        try:
            preciominimo = int(input("Ingrese precio minimo de peli"))
            preciomaximo = int(input("Ingrese precio maximo de epli "))
            
            if preciominimo >= 0 and preciomaximo >= 0 and preciominimo <= preciomaximo:
                peliculasaencontrar = []
                for codigosdelcine in cartelera:
                    datosdelcine = cartelera[codigosdelcine]
                    precios = datosdelcine[0]
                    cuposquequedan = datosdelcine[1]
                    
                    if precios >= preciominimo and precios <= preciomaximo and cuposquequedan > 0:
                        informaciopeliculas = peliculas[codigosdelcine]
                        titulosdepelicula = informaciopeliculas[0]
                        peliculasanterior = titulosdepelicula + " " + codigosdelcine
                        peliculasaencontrar.append(peliculasanterior)
                
                if peliculasaencontrar:
                    peliculasaencontrar.sort()
                    print("Los precios de las siguientes peliculas son")
                    for listaenpeliculas in peliculasaencontrar:
                        print(listaenpeliculas)
                else:
                    print("No hay peliculas con ese nombre ")
            else:
                print("Valor invalido error error error ")
        except ValueError:
            print("Debe ser intente nuevament")
            
    elif x == "3":
        while True:
            codigoactual = input("Ingrese pecula ")
            codigoacambiar = codigoactual.replace(" ", "")
            codigonuevo = codigoacambiar.upper()
            
            existe = False
            for cartelera22 in cartelera:
                if cartelera22 == codigonuevo:
                    existe = True
                    
            if existe:
                try:
                    precionuevo = int(input("Ingrese nueprecio a poner "))
                    if precionuevo > 0:
                        datosdelacartel = cartelera[codigonuevo]
                        datosdelacartel[0] = precionuevo
                        print("Precio puestoactual")
                    else:
                        print("Debe ingresar un valorro positivo")
                except ValueError:
                    print("Debe ingresar un valor enero positivo")
            else:
                print("El código no existe lamentablemente")
                
            actualizaprecioxd = input("¿Desea actualiza otro precio ??? ")
            actualizaprecioxdxd2 = actualizaprecioxd.replace(" ", "")
            actualizacion = actualizaprecioxdxd2.upper()
            if actualizacion == "N":
                break
                
    elif x == "4":
        ingresoelcodigo = input("Ingresa el codigo codigo")
        ingresoeltitulo = input("Ingresa el titulloo ")
        ingresoelgenero = input("Ingresa el genera ")
        
        try:
            duracion = int(input("Ingreso de la duracion de la peli "))
            clasificado = input("Ingrese la clasificacioon de la peli ")
            idioma = input("Ingrese idioma: ")
            pelicula3d = input("esta disponible en 3D s para si y n para no ")
            precio = int(input("Ingrese precio a poner "))
            cuposs = int(input("Ingrese cupos a poner "))
            
           
            codigoaver = ingresoelcodigo.replace(" ", "").upper()
            
            existenciapelicula = False
            for a in peliculas:
                if a == codigoaver:
                    existenciapelicula = True
            
            verificoelcodigo = False
            if codigoaver != "" and not existenciapelicula:
                verificoelcodigo = True
                
            verificoeltitulo = False
            if ingresoeltitulo.replace(" ", "") != "":
                verificoeltitulo = True
                
            verificoelgenero = False
            if ingresoelgenero.replace(" ", "") != "":
                verificoelgenero = True
                
            verificoladuracion = False
            if duracion > 0:
                verificoladuracion = True
                
            clasificopelicula = clasificado.replace(" ", "").upper()
            verificooclasificado = False
            if clasificopelicula == "A" or clasificopelicula == "B" or clasificopelicula == "C":
                verificooclasificado = True
                
            pelinormal = False
            if idioma.replace(" ", "") != "":
                pelinormal = True
                
            espectador = pelicula3d.replace(" ", "").upper()
            peli3d = False
            if espectador == "S" or espectador == "N":
                peli3d = True
                
            preciopeli = False
            if precio > 0:
                preciopeli = True
                
            vercupo = False
            if cuposs >= 0:
                vercupo = True
                
            if verificoelcodigo and verificoeltitulo and verificoelgenero and verificoladuracion and verificooclasificado and pelinormal and peli3d and preciopeli and vercupo:
          
                f = False
                if espectador == "S":
                    f = True
                    
                peliculas[codigoaver] = [ingresoeltitulo, ingresoelgenero, duracion, clasificopelicula, idioma, f]
                cartelera[codigoaver] = [precio, cuposs]
                print("Película agregada")
            else:
                print("Datos inválido no puedes registrar la película.")
        except ValueError:
            print("error es un  dato no numérico ")
            
    elif x == "5":
        codigocodigo = input("Ingrese código: ")
        verificandoelcodigo = codigocodigo.replace(" ", "").upper()
        
        existenciaenlacartelera = False
        for kambiokartelera in cartelera:
            if kambiokartelera == verificandoelcodigo:
                existenciaenlacartelera = True
                
        if existenciaenlacartelera:
            del peliculas[verificandoelcodigo]
            del cartelera[verificandoelcodigo]
            print("Película eliminada")
        else:
            print("El código a canjear no existe, expiro o es nulo.")
            
    elif x == "6":
        print("Que tenga una excelente tarde de peliculas")
        break
    else:
        print("Opción no válida. Por favor, selecciona una opción válida.")