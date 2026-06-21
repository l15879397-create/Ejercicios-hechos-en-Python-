#--------------------------------------------
#SISTEMA DE CONTACTOS
#BY:LUIS SIN DIAS
#--------------------------------------------


def mostrar_menu():
    print("\n--- AGENDAR CONTACTOS ---")
    print("1. Registrar nuevo contacto")
    print("2. Buscar contacto")
    print("3. Mostrar todos los contactos")
    print("4. Eliminar contacto")
    print("5. Salir")

def gestionar_contactos():
    agenda = {}

    while True:
        mostrar_menu()
        opcion = input("\nSeleccione una opción (1-5): ")

        if opcion == '1':
            nombre = input("Ingrese el nombre del contacto: ")
            telefono = input("Ingrese el teléfono: ")
            agenda[nombre] = telefono
            print(f"¡Contacto '{nombre}' registrado exitosamente!")

        elif opcion == '2':
            nombre = input("Ingrese el nombre a buscar: ")
            if nombre in agenda:
                print(f"Contacto encontrado - Nombre: {nombre}, Teléfono: {agenda[nombre]}")
            else:
                print(f"No se encontró ningún contacto con el nombre '{nombre}'.")

        elif opcion == '3':
            if not agenda:
                print("La agenda está vacía.")
            else:
                print("\n--- LISTA DE CONTACTOS ---")
                for nombre, telefono in agenda.items():
                    print(f"Nombre: {nombre} | Teléfono: {telefono}")

        elif opcion == '4':
            nombre = input("Ingrese el nombre del contacto a eliminar: ")
            if nombre in agenda:
                del agenda[nombre]
                print(f"Contacto '{nombre}' eliminado correctamente")
            else:
                print(f"No se encontró un contacto con el nombre '{nombre}'.")

        elif opcion == '5':
            print("Hasta la proxima aventura nuv")
            break
        else:
            print("error, ingrese un número del 1 al 5.")

if __name__ == "__main__":
    gestionar_contactos()
