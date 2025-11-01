#cargar un listado en el disccionarios 
#imprimir un listado de los productos cargados
#consultar un producto por su clave, mostrar nombre y cantidad en stock
#mostrar un listado de productos que sea =a 0



lista = []

def cargar(lista):
    producto = {}
    nombre = input("Ingrese nombre del producto: ")
    precio = float(input("Ingrese precio del producto: "))
    stock = int(input("Ingrese cantidad disponible: "))
    
    producto["nombre"] = nombre
    producto["precio"] = precio
    producto["stock"] = stock
    lista.append(producto)

def buscar(lista):
    consulta = input("Ingrese nombre del producto que desea encontrar: ")
    
    
    encontrado = False
    for producto in lista:
        if producto["nombre"].lower() == consulta.lower():
            print("Producto encontrado:", producto)
            encontrado = True
            break
    if not encontrado:
        print("Producto no encontrado.")
        
        

# Ejecución
cargar(lista)
buscar(lista)