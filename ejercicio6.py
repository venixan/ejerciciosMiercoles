def mostrar_menu():
    print("=== GESTIÓN DE ESTUDIANTES ===")
    print("1. Agregar estudiante.")
    print("2. Buscara estudiante.")
    print("3. Elimiar estudiante.")
    print("4. Mostrar estudiantes.")
    print("5. Salir.")

def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese opción(1-5): "))
            if opcion >=1 and opcion<=5:
                return opcion
            print("ERRoR!! opción no válida.")
        except ValueError:
            print("ERROR!! debe ingresar un número entero.")

def validar_nombre_estudiante(valor,lista:list,es_nuevo=True):
    if len (valor)<3:
        return False, "ERROR!! el estudiante debe tener almenos 3 caracteres"
    if es_nuevo and (valor in lista):
        return False, "ERROR!! el estudiante ya se encuentra registrado."
    if not es_nuevo and (valor not in lista):
        return False, "ERROR!! el estudiante no existe en los registros."
    return True, "Nombre verificado con éxito"

estudiantes = []

while True:
    mostrar_menu()
    opcion = leer_opcion()
    if opcion == 1:
        nombre = input("Inrese nombre del estudiante a agregar: ")
        validacion, mensajito = validar_nombre_estudiante(nombre, estudiantes, es_nuevo=True)
        if not validacion:
            print(mensajito)
            continue
        estudiantes.append(nombre)
        print("Estudiante agregado con éxito!!")
    elif opcion == 2:
        nombre = input("Ingrese nombre del estudiante que desea buscar: ")
        validacion, mensajito = validar_nombre_estudiante(nombre, estudiantes, es_nuevo=True)
        if not validacion:
            print(mensajito)
            continue
        print(f"REsultado: El estudiante {nombre} esta registrado en el sistema. ")
    elif opcion == 3:
        nombre = input("Ingrese nombre del estudiante a eliminar: ").strip()
        validacion, mensajito = validar_nombre_estudiante(nombre, estudiantes, es_nuevo=True)  
        if not validacion:
            print(mensajito)
            continue
        estudiantes.remove(nombre)
        print("Estudiante eliminado correctamente del sistema.")
    elif opcion==4:
        if len(estudiantes) == 0:
            print("Actualmente no hay estudiante registrados.")
        else:
            print("--- Listado oficial ---") 
            for x, estudiante in enumerate(estudiantes, 1):
                print(f"{x}. {estudiante}")    
    else:
         print("Hasta luego!")
         break                     