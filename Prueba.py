def menu():
    print("==============MENÚ PRINCIPAL==============")
    print("1. Copias por género")
    print("2. Búsqueda de álbumes por rango de precio")
    print("3. Actualizar precio del álbum")
    print("4. Agregar álbum")
    print("5. Eliminar álbum")
    print("6. Salir")
    print("==========================================")

def Leer_opcion():
    while True:
        try:
            opcion=int(input("Ingrese una Opción: "))
            if opcion >=1 and opcion <= 6:
                return opcion
            else:
                print("Debe ingresar una Opción dentro del Rango")
        except:
            print("Error, Debe Ingresar un valor numerico Valido.")

def validar_texto(texto):
    if texto == "".strip():
        return False
    return True

def validar_numero(numero_str):
    try:
        numero=int(numero_str)
        if numero >0:
            return True
        else:
            return False
    except ValueError:
        return False

def validar_año(copias_str):
    try:
        copias=int(copias_str)
        if copias >=0:
            return True
        else:
            return False
    except ValueError:
        return False

def validar_pais(pais):
    if pais =="S":
        return True
    else:
        return False

def copias_generos(albumes, catalogo,genero):
    nombregen=input("Ingrese el Nombre de un genero musical: ").strip().lower()
    for i,genero in albumes:
        print

def buscar_codigo(diccionario, codigo):

    codigo=validar_numero(codigo)

    for codigo in diccionario:
        if codigo== catalogo([0]):
            print("codigo encontrado")
        
def busqueda_precio(albumes, catalogo,p_min,p_max):
    print

def actualizar_precio(catalogo,codigo,nuevo_precio):
    print


def agregar_album(albumes, catalogo, codigo,pais, titulo, artista, genero, añolanzamiento,sellodiscografico,es_nacional,precio,copias):
    codigo=input("Ingrese el codigo del Álbum: ")
    titulo=input("Ingrese el Título del Álbum: ")
    artista=input("Ingrese el Artista del Álbum: ")
    genero=input("Ingrese el Genero del Álbum: ")
    añolanzamiento=input("Ingrese el año de lanzamiento del Álbum: ")
    sellodiscografico=input("Ingrese el sello discográfico del Álbum: ")
    pais=input("¿Es nacional?: ")
    precio=input("Ingrese el precio del Álbum: ")
    copias=input("Ingrese la cantidad de Copias del Álbum: ")

    if not validar_numero(codigo):
        print("¡Error!, Ingrese un codigo Valido.")
        return

    if not validar_texto(titulo):
        print("¡Error!, Ingrese un Titulo Valido.")
        return
    
    if not validar_texto(artista):
        print("¡Error!, Ingrese un Nombre Valido.")
        return

    if not validar_texto(genero):
        print("¡Error!, Ingrese un Genero Valido.")
        return

    if not validar_año(añolanzamiento):
        print("¡Error!, Ingrese un año de lanzamiento valido.")
        return

    if not validar_numero(precio):
        print("¡Error, Ingrese un Precio Valido.")
        return

    if not validar_numero(copias):
        print("¡Error!, Ingrese un numero de Copias Valido.")


    print(f"¡El album {titulo} Ha sido Agregado Correctamente!")

def eliminar_albumes(albumes,catalogo,codigo):
    Cod_album_eliminar=validar_texto(codigo)



def programa_principal():

    Albumes={'AL001': ['Tierra y Mar', 'Los Porteños', 'rock', 2018,'SonidosSur', True],
             'AL002': ['Noche Eterna', 'Dark Room','metal', 2020,'NightLabel',False],
             'AL003': ['Pop Hits 2022', 'Varios', 'Pop', 2022,'GlobalBeats',False],
             'AL004': ['Alma Latina', 'C.Reyes', 'salsa', 2019, 'RitmoVivo', True],
             'AL005': ['Jazz en casa','The Blue Trio', 'Jazz',2021, 'BlueNote', False],
             'AL006': ['Electronica 5.0', 'DJ Phantom', 'electronica',2023,'WaveSound',False]}

    Catalogo={'AL001': [9990, 8],
              'AL002': [11990, 0],
              'AL003': [7990, 15],
              'AL004': [9990, 4],
              'AL005': [13990, 2],
              'AL006': [8990, 7]}

    



    ejecucion=True
    menu()

    opcion=Leer_opcion()


    while ejecucion:
            if opcion == 1:
                copias_generos(Albumes,Catalogo,)
            elif opcion ==2:
                while True:
                    try:
                        p_min=int(input("Ingrese el precio Minimo del album: "))
                        p_max=int(input("Ingrese el Precio Maximo del album:"))
                        if p_min <= p_max:
                            busqueda_precio(Albumes,Catalogo,p_min,p_max)
                        else:
                            print("¡Error!, Debe Volver a Intentarlo.")
                            
                    except ValueError:
                        print("¡Error!, Debe ingresar un Valor numerico Valido")
                
            elif opcion ==3:
                buscar_codigo(Albumes,Catalogo)
            elif opcion ==4:
                agregar_album(Albumes,Catalogo)
                
            elif opcion ==5:
                eliminar_albumes(Albumes,Catalogo)
                
            elif opcion ==6:
                print("Programa Finalizado...")
                ejecucion = False
            


programa_principal()
