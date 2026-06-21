# ----------------------------------------------
# SISTEMA BANCARIO 
# BY: Lucho sin diaz
# ----------------------------------------------


saldo = 1000000

print("=== BIENVENIDO AL SISTEMA BANCARIO ===")


while True:
    print("\n--- MENÚ DE OPCIONES ---")

    print("1. Consultar saldo")
    print("2. Realizar depósito")
    print("3. Efectuar retiro")
    print("4. Salir del sistema")
    
    opcion = input("Seleccione una opción (1-4): ")
    print("-----------------------------")
   
    if opcion == "1":
        print(f"Su saldo actual es: ${saldo:.2f}")
        

    elif opcion == "2":
        deposito = float(input("Ingrese la cantidad de dinero a depositar: $"))
        if deposito > 0:
            saldo += deposito 
            print(f"¡Depósito exitoso!se deposito ${deposito:.2f} a su cuenta.")
        else:
            print("Error: La cantidad a depositar debe ser mayor a 0.")
            

    elif opcion == "3":
        retiro = float(input("Monto a retirar: $"))
        if retiro > 0:
            if retiro <= saldo:
                saldo -= retiro  
                print(f"¡Retiro exitoso! Retire sus ${retiro:.2f} de la bandeja.")
            else:
                print("¡ERROR: Fondos insuficientes!")
                print(f"Intenta retirar ${retiro:.2f}, pero su saldo disponible es de ${saldo:.2f}.")
        else:
            print("Error: La cantidad a retirar debe ser mayor a 0.")
            
    elif opcion == "4":
        print("Cerrando sesión...Gracias por confiar en el sistema!")
        break 
        
    else:
        print("Opción no válida. Por favor, elija un número del 1 al 4.")