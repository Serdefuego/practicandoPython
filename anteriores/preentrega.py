producto=[]

def menu():
    opccion=int(input("ingrese numero de opccion que desea realizar \n1-cargar \n2-buscar \n3-eliminar \n4-imprimir \n5-imprimir"))
    
    match opccion:
        case 1:
            cargar()
        case 2:
            buscar(producto)
        case 3:
            eliminar(producto)
        case 4:
            imprimir(producto)
        case 5:
            print("gracias por utilizar nuestro servicio")
           
        
        
def cargar ():
    productoa=[]
    nombre=input("ingrese nombre de producto")
    precio=float(input("ingrese precio"))
    productoa.append(nombre)
    productoa.append(precio)
    producto.append(productoa)
  
def buscar(producto):
    busqueda=input("¿que producto desea encontrar?")
    for i in range(len(producto)):
        if producto[i]==busqueda:
            print("producto encontrado!!,",producto[i].nombre,"precio: ",producto[i].precio)
        else: 
            print("no se pudo encontrar el producto")

                  
def imprimir(producto):
    print(producto)    
    
    
def eliminar(producto):
    elimado=input("que producto desea eliminar")
    for i in range(len(producto)):
        if producto[i]==elimado:
            producto[i].delete()
            print("se ah eliminado el producto")
        else:
            print("no se ah encontrado el producto para elimanarlo")
menu()