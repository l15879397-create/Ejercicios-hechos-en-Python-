#-----------------------------
#SISTEMA PARA ANALIAR TEXTO
#-----------------------------

def analizar_texto(texto):
    total_caracteres = len(texto)
    
    caracteres_sin_espacios = len(texto.replace(" ", ""))
    palabras = texto.split()
    total_palabras = len(palabras)
    vocales = "aeiouAEIOU"
    total_vocales = sum(1 for caracter in texto if caracter in vocales)
    
    if palabras:
        palabra_mas_larga = max(palabras, key=len)
        palabra_mas_corta = min(palabras, key=len)
    else:
        palabra_mas_larga = "Ninguna"
        palabra_mas_corta = "Ninguna"

    print("\n ================================")
    print("      RESULTADOS DEL ANÁLISIS      ")
    print("====================================")
    print(f" Cantidad de palabras:{total_palabras}")
    print(f" Caracteres (con espacios):{total_caracteres}")
    print(f" Caracteres (sin espacios):{caracteres_sin_espacios}")
    print(f" Cantidad de vocales:{total_vocales}")
    print(f" Palabra más larga:'{palabra_mas_larga}'")
    print(f" Palabra más corta:'{palabra_mas_corta}'")
    print("\n ================================")

def iniciar_programa():
    print("sistema de analizar palabras")
    
    while True:
        entrada = input("Ingrese el texto a analizar (o escriba 'salir' para terminar): ")
        

        if entrada.strip().lower() == 'salir':
            print(" hasta pronto")
            break
            
        if not entrada.strip():
            print("Error,intente de nuevo\n")
            continue
            
        analizar_texto(entrada)

if __name__ == "__main__":
    iniciar_programa()
