print("---GRIMES DISC SHOP---")
discos=[
    {
        "Nombre del disco": "Visions",
        "Precio del disco: $":500,
        "Artista": "Grimes",
        "Stock":10
    },
    {
        "Nombre del disco": "Masterpiece",
        "Precio del disco: $":500,
        "Artista": "Big Thief",
        "Stock":10
    },
    {
        "Nombre del disco": "GREENGREEN",
        "Precio del disco: $":600,
        "Artista": "Cortis",
        "Stock":10
    },
    {
        "Nombre del disco": "COLOR OUTSIDE THE LINES",
        "Precio del disco: $":400,
        "Artista": "Cortis",
        "Stock": 20
    },
    {
        "Nombre del disco": "Mezzanine",
        "Precio del disco: $":700,
        "Artista": "Massive attack",
        "Stock": 7
    },
    {
        "Nombre del disco": "Two Hands",
        "Precio del disco: $":400,
        "Artista": "Big Thief",
        "Stock": 5
    },
    {
        "Nombre del disco": "In the aeroplane over the sea",
        "Precio del disco: $":400,
        "Artista": "Neutral Milk Hotel",
        "Stock": 0
    },
    {
        "Nombre del disco": "The rise and fall of a midwest princess",
        "Precio del disco: $":800,
        "Artista": "Chappell Roan",
        "Stock": 4
    },
    {
        "Nombre del disco": "Preacher´s Daughter",
        "Precio del disco: $":800,
        "Artista": "Ethel Cain",
        "Stock": 4
    },
    {
        "Nombre del disco": "Willoughby Tucker, I will always love you",
        "Precio del disco: $":800,
        "Artista": "Ethel Cain",
        "Stock": 5
    },
    {
        "Nombre del disco": "Art Angels",
        "Precio del disco: $":800,
        "Artista": "Grimes",
        "Stock": 7
    },
    {
        "Nombre del disco": "DarkBloom",
        "Precio del disco: $":800,
        "Artista": "Grimes",
        "Stock": 7
    },
    {
        "Nombre del disco": "When the pawn...",
        "Precio del disco: $":800,
        "Artista": "Fiona Apple",
        "Stock": 4
    },
    {
        "Nombre del disco": "Blue Lines",
        "Precio del disco: $":400,
        "Artista": "Massive Attack",
        "Stock": 2
    },
    {
        "Nombre del disco": "Post",
        "Precio del disco: $":300,
        "Artista": "Bjork",
        "Stock": 6
    },
    {
        "Nombre del disco": "Heaven or Las Vegas",
        "Precio del disco: $":400,
        "Artista": "Cocteau Twins",
        "Stock": 5
    },
    {
        "Nombre del disco": "Tidal",
        "Precio del disco: $":600,
        "Artista": "Fiona Apple",
        "Stock": 4
    },
    {
        "Nombre del disco": "Stereotype A",
        "Precio del disco: $":300,
        "Artista": "Cibbo Matto",
        "Stock": 7
    },
    {
        "Nombre del disco": "I saw the tv glow",
        "Precio del disco: $":200,
        "Artista": "Alex G",
        "Stock": 3
    },
    {
        "Nombre del disco": "Paranoid Cocoon",
        "Precio del disco: $":400,
        "Artista": "Cotton Jones",
        "Stock": 9
    }


]
# REQUISITO 1 Mostrar las opciones del menú
menu = ["1. Agregar disco"
"2. Ver discos"
"3. Eliminar disco"
"4. Modificar disco"
"5. Mostrar discos en espera de restock"
"6. Buscar discos por cierto criterio"
"7. Vender disco"
"8. Salir"
]
op=0
#REQUISITO 8 SALIR DEL SISTEMA
while op!=8:
    print(menu)
    op=int(input("Ingrese el número de la opción que desea: "))
    if op==8:
        break

    #REQUISITO 2 AGREGAR REGISTROS
    if op==1:
        album={
            "Nombre del disco": input("Ingrese el nombre del disco: "),
            "Precio del disco: $": float(input("Ingrese el precio del disco: $")),
            "Artista": input("Ingresa el nombre del artista: "),
            "Stock":int(input("Ingrese la cantidad de discos"))
        }
        discos.append(album)
    #REQUISITO 3 VER LOS REGISTROS
    elif op==2:
        for disco in discos:
            print(disco)
    #REQUISIO 4 ELIMINAR REGISTROS
    elif op==3:
        for disco in discos:
            print(disco)
        discoEliminar=input("Ingrese el nombre del disco que desea eliminar: ")
        i=0
        while i < len(discos):
                if discos[i]["Nombre del disco"] == discoEliminar:
                    print("Disco eliminado correctamente")
                    discos.remove(discos[i])
                    for disco in discos:
                            print(disco)
                else:
                    i=i+1
     #REQUISITO 5 MODIFICAR REGISTROS
    elif op==4:
        for disco in discos:
             print(disco)
        discoMod=input("Ingrese el nombre del disco que quiere modificar")
        i=0
        while i < len(discos):
            if discos[i]["Nombre del disco"] == discoMod:
                print("1.Nombre del disco")
                print("2.Precio del disco")
                print("3.Artista del disco")
                print("4.cantidad en stock")
                opMod=int(input("¿Qué desea modificar del disco?"))
                if opMod==1:
                    nuevoNom=input("Ingrese el nuevo nombre")
                    discos[i]["Nombre del disco"] = nuevoNom
                    for disco in discos:
                        print(disco)   
                elif opMod==2:
                    nuevoPre=int(input("Ingrese el nuevo precio"))
                    discos[i]["Precio del disco: $"] = nuevoPre
                    for disco in discos:
                        print(disco)
                elif opMod==3:
                    nuevoArt=input("Ingrese el nuevo artista")
                    discos[i]["Artista"] = nuevoArt
                    for disco in discos:
                        print(disco)
                elif opMod==4:
                    nuevoSto=int(input("Ingrese la nueva cantidad en stock"))
                    discos[i]["Stock"] = nuevoSto
                    for disco in discos:
                        print(disco)
            i=i+1
#REQUISITO 6 BUSCAR REGISTROS
    elif op==5:
        i=0
        while i < len(discos):
         for disco in discos:
            if discos[i]["Stock"] == 0:
                print("Este disco está en espera de restock:")
                print(disco)
                i=i+1
            else:
                print("Todos los discos cuentan con cantidad suficiente")
                i=i+1
    #REQUSIITO 7 BUSQUEDA POR CRITERIO
    elif op==6:
        print("---CRITERIOS---")
        print("1.Artista")
        print("2.Precio")
        crit=int(input("¿Que criterio quiere usar para buscar su disco? "))
        if crit==1:
            art=input("¿Que artista quiere buscar?")
            i=0
            while i < len(discos):
                if discos[i]["Artista"] == art:
                    print(discos[i])
                i=i+1
        elif crit==2:
            precio=int(input("¿Que precio desea buscar?"))
            i=0
            encontrado=0
            while i < len(discos):
                if discos[i]["Precio del disco: $"] == precio:
                    print(discos[i])
                    encontrado=1
                i=i+1
            if encontrado==0:
                print("No existen discos con ese precio")
        
        else:
            print("No existe ese crtiterio")

    elif op==7:
        for disco in discos:
            print(disco)
        discoVen=input("¿Que disco desea vender?")
        venCan=int(input("¿Cuantos discos desea vender?"))
        i=0
        while i < len(discos):
            if discoVen==discos[i]["Nombre del disco"]:
                if venCan<= discos[i]["Stock"]:
                    discos[i]["Stock"] = discos[i]["Stock"] - venCan
                    print("Venta realizada exitosamente")
                    print(discos[i])
                else:
                    print("No se cuenta con la cantidad suficiente de discos")
                    break
            i=i+1