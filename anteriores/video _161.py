#definir 3 diccionarios de alumnos cada diccionario
#debera tener alojada en una lista y dentro de la lista
#2 tuplas una con el nombre de la materia y otra la nota

alumno1={}
alumno2={}
alumno3={}

def cargar_alumno(estudiante):
    
    nombre=input("ingrese nombre")
    materia=input("ingrese nombre de la materia")
    nota=int(input("ingrese nota"))
    
    estudiante["nombre"]=nombre
    estudiante["materia"]=materia
    estudiante["nota"]=nota
    
    
    print(estudiante)
    
cargar_alumno(alumno1)


