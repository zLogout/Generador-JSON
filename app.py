#crear un programa que permita al usuario generar archivos JSON 
import os
import json

running = True
bool1 = True
bool2 = True

#clave valor clave valor clave valor

while running:
    print("Bienvenido a el generador de archivos JSON")
    nombre_archivo =input("Escribe el nombre del programa: ")
    print("El nombre del programa ha sido guardado...")
    selection = input("Ahora, escribe si deseas iniciar con un objeto o con una lista: ")
    if selection == "objeto":
        nombre_archivo = {}
        print("\nhas elegido inciar con un objeto")
        print("Por favor, digite las clave con su valor")
        clave_input=input("cuando termine, escriba 'salir': ")
        while bool1:
            if clave_input == "salir":
                bool1 = False
                print("saliendo...\n")
            else:
                clave = clave_input
                for objetos in clave:
                    nombre_archivo(clave)
                valor_input=input(f"Clave guardada, ahora digite el valor para la clave {clave} o digite 'salir' para salir")
                if valor_input == "salir":
                    bool1 = False
                    print("saliendo...\n") 
                else:
                    valor = valor_input


                
        for objetos in objeto:
            print(objetos)
            objetos+1

        print("\nAhora, eli")

datos[clave] = valor

    else:
        print("has elegido inciar con una lista")