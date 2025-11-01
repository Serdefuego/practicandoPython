#lista de productos
productos=[["azucar","dulcor",200],["yerva","playadito",300],["agua","vitale",100]]

#input del menu
menu=int(input("seleccione el numero de la  opccion a realizar , 1 buscar ,2 agregar,3 eliminar ,4 mostrar,5 salir "))




#funcion para buscar producto
def buscar():
    nombre=input("ingrese nombre del producto que desea buscar ")
    for i in range(len(productos)):
        for x in range(len(productos[i])):
            if productos[i][0]==nombre:
                encontrado=productos[i]
                return encontrado
                print("producto encontrado")
                
            else: print("producto no encontrado")
      
encontrado= buscar()

def mostrar(encontrado):
    print("este es el detalle del producto ",encontrado)

#funcion que captura el valor y despliega las funciones para realizar la accion       
def capturaOpccion(menu):
    match menu:
        case 1:
            buscar()
        case 2:
            print("agregar producto")
        case 3:
            print("eliminar")
        case 4:
            mostrar(encontrado)
        case 5:
            print("salir")
            
    