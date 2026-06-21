# ----------------------------------------------
# SISTEMA DE REGISTRO ACADEMICO DE ESTUDIANTES
# BY: Lucho sin diaz
# ----------------------------------------------

registros = []

while True:
    print("\n---REGISTRAR ESTUDIANTE---")
    
    nombre = input("ESCRIBA EL NOMBRE DEL ESTUDIANTE: ")
    edad = input("ESCRIBA LA EDAD DEL ESTUDIANTE: ")
    grado = input("ESCRIBA EL GRADO DEL ESTUDIANTE: ")
    
    cantidad_notas = int(input(f"cuantas notas va a ingresar {nombre}: "))
    suma_notas = 0
    
    for notas in range(1, cantidad_notas + 1):
        nota = float(input(f"ingrese numero de notas {notas}: "))
        suma_notas += nota
        
    promedio = suma_notas / cantidad_notas
    
    print("=====================")
    print(f"informe: {nombre.upper()}")
    print(f"Promedio final: {promedio:.2f}")
    
    NOTA_MINIMA = 3.0
    if promedio >= NOTA_MINIMA:
        print("Estado: ¡APROBADO!")
    else:
        print("Estado: REPROBADO.")
    print("="*30)
    
    registro = [nombre, edad, grado, cantidad_notas, promedio]
    registros.append(registro)
    
    print("estudiante registrado correctamente.\n")
    
    # --------------------------------------------------------
    # SECCIÓN NUEVA: CONTROL DE SALIDA del sistema
    # --------------------------------------------------------
    opcion = input("¿Desea registrar otro estudiante? (S/N): ").upper()
    
    if opcion == 'N':
        print("\nSaliendo del sistema académico... ¡Hasta luego!")
        break 



