#Listas globales 
#Lista tareas: Registra las tareas tareas=[] 
#Lista tarea completa: Registra tareas pendientes y completadas 
tarea_completa=[] 
#Funciones def menu(): print("--------------------MENÚ----------------------") 
print("1. Ver tareas") 
print("2. Agregar tarea") 
print("3. Completar tarea") 
print("4. Eliminar tarea") 
print("5. Salir") 
def ver_tareas(): 
  for i in range(len(tareas)): 
    print(i+1, tareas[i], " [", tarea_completa[i], "]") 
def agregar_tarea(): 
    print("Ingrese su nueva tarea:") 
    nueva_tarea=input() 
  tareas.append(nueva_tarea) 
    tarea_completa.append("Pendiente") 
def completar_tarea(): 
  print("Ingrese número de tarea a completar:") 
  num_tarea_completa= int(input()) 
  tarea_completa[num_tarea_completa-1]="Completada" 
def eliminar_tarea(index_tarea_a_eliminar): 
  tareas.pop(index_tarea_a_eliminar-1) 
  tarea_completa.pop(index_tarea_a_eliminar-1) 
#--------------------------------------------- 
#-------------Gestor de tareas---------------- 
#--------------------------------------------- 
#Variables globales 
num_tareas=len(tareas) 
num_tareas_completas=0 
#Conteo de tareas completas 
for i in range(len(tarea_completa)): 
if tarea_completa[i] == "Completada": 
  num_tareas_completas=num_tareas_completas+1 
else: num_tareas_completas=num_tareas_completas 
  #Conteo de progreso 
print("Tareas completadas: ", num_tareas_completas, "/", num_tareas) 
#Menú en bucle hasta presionar la salida Opción (5) 
opcion=0 
while opcion != 5: 
  #Visualización del menú 
  menu() 
  print("Seleccione una opción: ") 
  opcion= int(input()) 
  #Opciones 
if opcion==1: 
  print("---------------------TAREAS-------------------") 
  ver_tareas() 
elif opcion==2: 
  agregar_tarea() 
  print("----------TAREAS ACTUALIZADAS-----------") 
  ver_tareas() 
elif opcion==3: 
  completar_tarea() 
elif opcion==4: 
  yes_or_no="n" 
  while yes_or_no!="y": 
    print("Ingrese número de tarea a eliminar:") 
    index_tarea_a_eliminar= int(input()) 
    print("¿Seguro que deseas eliminar la tarea: ?", tareas[index_tarea_a_eliminar-1], "\n¿Y/N?") 
    yes_or_no= input().lower() 
    if yes_or_no=="y": 
      eliminar_tarea(index_tarea_a_eliminar) 
      print("----------TAREAS ACTUALIZADAS-----------") 
      ver_tareas() 
    elif yes_or_no=="n": 
      print("Seleccione su tarea a eliminar correctamente") 
    else: print("Seleccione Y para confirmar o N para negar") 
elif opcion==5: 
  print("Gracias") 
else: print("Error") 
  print("Selecciona una opción válida")
