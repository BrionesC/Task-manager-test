#Sistema de Gestión de tareas
#(Task Manager en consola)
#Author: Briones Coello Doménica

#Programa en Python que permite gestionar tareas personales
#desde la terminal

#Crear tareas
#Editar tareas
#Eliminar tareas
#Marcar tareas como completadas
#Filtrar tareas por estado
#Guardar tareas en memoria durante la ejecución
#validar entrada de usuario

import json

#---------------------------------------------
#-----------------Archivo---------------------
#---------------------------------------------
ARCHIVO= "tareas.json"

#---------------------------------------------
#--------------Funciones JSON-----------------
#---------------------------------------------
def cargar_tareas():
    try:
        with open(ARCHIVO, "r") as archivo:
            return json.load(archivo)
    except:
        return[]
    
def guardar_tareas(tareas):
    with open(ARCHIVO, "w") as archivo:
        json.dump(tareas, archivo, indent=4)

#Lista tareas: Registra las tareas
#tareas=[]
#---------------------------------------------
#-----------Funciones principales-------------
#---------------------------------------------

def menu():
    print("\n--------------------MENÚ----------------------")
    print("1. Ver tareas")
    print("2. Agregar tarea")
    print("3. Completar tarea")
    print("4. Eliminar tarea")
    print("5. Salir")

def ver_tareas(tareas):
    
    #for i in range(len(tareas)):
        #print(i+1, tareas[i], " [", tarea_completa[i], "]")
    
    if not tareas:
        print("No hay tareas")

    for i, tarea in enumerate(tareas):
        print(f"{i+1}.{tarea['nombre']}[{tarea['estado']}]")

def agregar_tarea(tareas):

    #print("Ingrese su nueva tarea:")
    #nueva_tarea=input()
    #tareas.append(nueva_tarea)
    #tarea_completa.append("Pendiente")

    nombre=input("Ingrese su nueva tarea: ")
    
    if nombre.strip()=="":
        print("Tarea inválida")
        return
    
    tareas.append({"nombre":nombre, "estado":"Pendiente"})
    guardar_tareas(tareas)

def completar_tarea(tareas):
    #print("Ingrese número de tarea a completar:")
    #num_tarea_completa= int(input())
    #tarea_completa[num_tarea_completa-1]="Completada"

    try:
        indice = int(input("Número de tarea a completar: ")) -1

        if 0 <= indice < len(tareas):
            tareas[indice]["estado"]="Completada"
            guardar_tareas(tareas)
        
        else:
            print("Número inválido")
    except:
        print("Entrada inválida")

def eliminar_tarea(index_tarea_a_eliminar):
        #tareas.pop(index_tarea_a_eliminar-1)
        #tarea_completa.pop(index_tarea_a_eliminar-1)
    
    try:
        indice = int(input("Número de tarea a eliminar: "))-1
        
        if 0 <= indice < len(tareas):
            confirmacion=input(f"¿Eliminar '{tareas[indice]['nombre']}'? (y/n)")
            if confirmacion=="y":
                tareas.pop(indice)
                guardar_tareas(tareas)
            else:
                print("Número inválido")
    except:
        print("Entrada inválida")
    
def mostrar_progreso(tareas):
    total=len(tareas)
    completadas=sum(1 for t in tareas if t["estado"]=="Completada")

    print("\nProgreso:{completadas}/{total} tareas completadas")

#---------------------------------------------
#------------Programa principal---------------
#---------------------------------------------

tareas = cargar_tareas()
opcion=0

#Menú en bucle hasta presionar la salida Opción (5)
while opcion != 5:
    mostrar_progreso(tareas)
    menu()

    try:
        opcion=int(input("Seleccione una opción:"))
    except:
        print("Entrada inválida")
        continue

    #Opciones
    if opcion==1:
        ver_tareas(tareas)

    elif opcion==2:
        agregar_tarea(tareas)
        print("----------TAREAS ACTUALIZADAS-----------")
        ver_tareas(tareas)

    elif opcion==3:
        completar_tarea(tareas)

    elif opcion==4:
        eliminar_tarea(tareas)
        
    elif opcion==5:
        print("Gracias por usar el gestor")

    else:
        print("Error")
        print("Opción inválida")