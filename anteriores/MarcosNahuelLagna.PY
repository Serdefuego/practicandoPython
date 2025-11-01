producto = []

def menu():
    while True:
        opcion = input(
            "Ingrese número de opción:\n"
            "1 - Cargar\n2 - Buscar\n3 - Eliminar\n4 - Imprimir\n5 - Salir\n> "
        )

        match opcion:
            case "1":
                cargar()
            case "2":
                buscar(producto)
            case "3":
                eliminar(producto)
            case "4":
                imprimir(producto)
            case "5":
                print("Gracias por utilizar nuestro servicio.")
                break
            case _:
                print("Opción no válida.")
        
def cargar():
    productoa = []
    nombre = input("Ingrese nombre de producto: ")
    precio = float(input("Ingrese precio: "))
    productoa.append(nombre)
    productoa.append(precio)
    producto.append(productoa)

def buscar(producto):
    busqueda = input("¿Qué producto desea encontrar? ")
    encontrado = False
    for i in range(len(producto)):
        if producto[i][0].lower() == busqueda.lower():
            print("¡Producto encontrado! Nombre:", producto[i][0], "Precio:", producto[i][1])
            encontrado = True
            break
    if not encontrado:
        print("No se pudo encontrar el producto.")

def imprimir(producto):
    print("Lista de productos:")
    for item in producto:
        print("Nombre:", item[0], "- Precio:", item[1])

def eliminar(producto):
    eliminado = input("¿Qué producto desea eliminar? ")
    encontrado = False
    for i in range(len(producto)):
        if producto[i][0].lower() == eliminado.lower():
            producto.pop(i)
            print("Se ha eliminado el producto.")
            encontrado = True
            break
    if not encontrado:
        print("No se ha encontrado el producto para eliminarlo.")

menu()