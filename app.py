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
    input("Ahora, escribe si deseas iniciar con un objeto o con una lista: ")
    if selection == "objeto":
        objeto = {}
        print("\nhas elegido inciar con un objeto \nPor favor digite las claves\n cuando termine, escriba 'salir': ")
        while bool1:
            u_input = input("---> ")
            if u_input == "salir":
                bool1 = False
            else:
                print("guardado...")
        print()
        print("\nAhora, eli")

    else:
        print("has elegido inciar con una lista")