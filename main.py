"""
Módulo : vista.main
Proporciona una interfaz de texto para el usuario final .
"""

from controlador import operaciones
from modelo import bd

def ejecutar_menu():
    """ Muestra el men ú principal e invoca las funciones del
        controlador."""
    
    bd.crear_tabla()

    while True:
        print("\n--- MENÚ CRUD ---")
        print("1. Agregar estudiante")
        print("2. Listar estudiantes")
        print("3. Actualizar nota")
        print("4. Eliminar estudiante")
        print("5. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            nombre = input("Nombre: ")
            nota = float(input("Ingrese la nota del estudiante (0-5): "))
            operaciones.agregar(nombre, nota)
            print(f" Estudiante '{ nombre }' agregado correctamente .")

        elif opcion == "2":
            registros = operaciones.listar ()
            if registros :
                print ("\ nID | Nombre | Nota ")
                print (" ---------------------")
                for est in registros :
                    print (f"{est[0]:<3} {est[1]:<10} {est[2]:>4.1f}")
            else :
                print ("No hay estudiantes registrados.")

        elif opcion == "3":
            nombre = input ("Nombre del estudiante a actualizar : ")
            nueva = float (input("Nueva nota: "))
            operaciones.actualizar (nombre, nueva)
            print (f"Nota de '{nombre}' actualizada.")
        
        elif opcion == "4":
            nombre = input ("Nombre del estudiante a eliminar : ")
            operaciones.eliminar (nombre)
            print (f" Registro de '{nombre}' eliminado.")

        elif opcion == "5":
            print ("Saliendo del programa .")
            break

        else:
            print ("Opción no válida. Intente de nuevo .")

if __name__ == "__main__":
    ejecutar_menu()