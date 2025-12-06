import os


#######################################################
# Selectores de archivo y carpeta


def selector_archivo():
    # Pedir al usuario que introduzca el nombre del archivo
    print("El archivo debe encontrarse en la carpeta donde se encuentra el programa")
    nombre = input("Introduce el nombre del archivo: ")
    print("-------------------------------------------------")
    print("\n")
    #Nombre del archivo sobre el que se va a hacer la comprobación
    nombre_archivo = os.getcwd() + nombre
    return(nombre_archivo)

def selector_carpeta():
    # Pedir al usuario que introduzca el nombre del archivo
    print("Si se introduce un espacio como nombre de carpeta, se tomará la carpeta donde está el archivo")
    nombre_carpeta = input("Introduce el nombre de la carpeta: ")
    print("-------------------------------------------------")
    print("\n")
    # Si no se selecciona carpeta, se usa la carpeta en la que se encuntra el programa
    if nombre_carpeta == ' ':
        nombre_carpeta = os.getcwd()
    else:
        nombre_carpeta = os.chdir(nombre_carpeta)
    # Listar archivos y carpetas
    archivos = os.listdir(nombre_carpeta)
    return(archivos)




########################################################################
# Funciones de patrones de busqueda


#patron "lo que _ pasa"
def sintaxis1(palabra1,palabra2,palabra4,lista):
    #Definimos variables de medida de la lista y el contador de grupos en 0
    #El numero que restamos es el numero de palabras de la funcion
    rango = len(lista) - 3
    contador = 0

    #Revisamos todas las palabras buscando el patron "lo que _ pasa"
    for i in range(rango):
        if lista[i] == palabra1 and lista[i + 1] == palabra2 and lista[i + 3] == palabra4:
            #Cada vez que pillamos el patrón sumamos 1 al contador
            contador += 1
    # Mostrar el resultado en un mensaje
    print("La secuencia <lo que _ pasa> aparece: " + str(contador))
    print("-------------------------------------------------")
    print("\n")
    return

####################################
#Añadir nuevas def a necesidad aqui
####################################


##############################################################
# Selector de archivo o archivos a tratar

print("-------------------------------------------------")
print("Inicio de programa de busqueda gramatical en txt") 
print("-------------------------------------------------")
print("\n")

selec = input("Por favor, introduzce 1 si deseas realizar la busqueda en un archivo concreto: ")
print("-------------------------------------------------")

if selec == 1:
    #Elegimos el archivo con pantalla, si copiamos esto despues, podremos cambiar el archivo
    nombre_file=selector_archivo()
else:
    #Si escogemos una carpeta, sacara una lista con todos los archivos que estan en esa carpeta
    archivos=selector_carpeta()


##############################################################
# Busquedas

#Palabras que se van a usar
p1 = 'lo'
p2 = 'que'
p3 = 'pasa'

def busquedas():
    sintaxis1(p1,p2,p3,lista)
    #Incluir aquí las busquedas que deseemos realizar para cada archivo a estudio
    #...
    return

#Ejecutamos las funciones que queremos si hemos seleccionado 1 archivo
#Leemos el archivo y metemos todo su contenido en una lista para manejarlo
if selec == 1:
    with open(nombre_file, 'r', encoding='utf-8') as archivo:
        contenido = archivo.read()
        lista = contenido.split()
        print("Comprobar " + nombre_file)
    busquedas()
else:
    #Ejecutamos las funciones que queremos si hemos seleccionado 1 carpeta
    for archivo in archivos:
        with open(archivo, 'r', encoding='utf-8') as arch:
            contenido = arch.read()
            lista = contenido.split()
            print("Comprobar " + archivo)   
        #Listado de busquedas gramaticales
        busquedas()

