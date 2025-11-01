diccionario_de_palabras = []

def carga():
    palabra = {}
    palabra["nombre"] = input("Ingrese la palabra: ")
    palabra["significado"] = input("Ingrese el significado: ")
    diccionario_de_palabras.append(palabra)

def buscar(diccionario):
    busqueda = input("Ingrese palabra a buscar: ")
    for item in diccionario:
        if busqueda == item["nombre"]:
            print("El significado de", busqueda, "es:", item["significado"])
            return
    print("Palabra no encontrada.")

# Cargar 3 palabras
for i in range(3):
    carga()

# Buscar una palabra
buscar(diccionario_de_palabras)