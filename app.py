#crear un programa que permita al usuario generar archivos JSON 
import os
import json

running = True
bool1 = True
bool2 = True

#clave valor clave valor clave valor

while running:
    selection = input("Bienvenido a el generador de archivos JSON, por favor digita deseas empezar con un objeto, o una lista: ")
    if selection == "objeto":
        print("\nhas elegido inciar con un objeto \nPor favor digite las claves\n cuando termine, escriba 'salir': ")
        while bool1:
            input("---> ")
            if input == "salir":
                bool1 = False
            else:
                print("guardado...")

    else:
        print("has elegido inciar con una lista")