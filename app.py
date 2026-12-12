#crear un programa que permita al usuario generar archivos JSON 
import os
import json
from pathlib import Path

running = True
bool1 = True
bool2 = True
#clave valor clave valor clave valor

while running:
    print("Bienvenido a el generador de archivos JSON")
    nombre_archivo =input("Escribe el nombre del programa: ")
    print("El nombre del programa ha sido guardado...")
    while bool1:
        for i in range(1):
            if i == 0:
                i+1
                continue
                selection = input("Ahora, escribe si deseas iniciar con un objeto o con una lista: ")
            else:
                selection = input("escribe si deseas iniciar con un objeto o con una lista: ")
            if selection == "objeto":
                datos_json = {}
                print("\nhas elegido inciar con un objeto")
                clave_input=input("digite la clave o escriba 'salir': ")
                if clave_input.lower() == "salir":
                     bool1 = False
                     print("saliendo...\n")
                     break
                else:
                    clave = clave_input
                    valor_input=input(f"Clave guardada, ahora digite el valor para '{clave}' o escriba 'salir' para salir: ")
                    if valor_input == "salir":
                        bool1 = False
                        print("saliendo...\n") 
                        break
                    else:
                        valor = valor_input
                        datos_json[clave] = valor
                    try:
                        if os.path.exists (nombre_archivo+".json"):
                            with open(nombre_archivo + ".json", "r", encoding="utf-8") as archivo:
                                lista_estudiante = json.load(archivo)
                        with open(nombre_archivo + ".json", "w", encoding="utf-8") as archivo:
                         json.dump(datos_json, archivo, indent=4)
                        print("tu archivo json ha sido generado con exito!")
                        break
                    except Exception as e:
                        print("error al guardar el JSON", e)  
                    #datos[clave] = valor
            else:
                print("has elegido inciar con una lista")
                datos_json = []
                while bucle_lista == True:
                    clave_input=input("digite el dato de la lista o escriba 'salir': ")
                    if clave_input.lower() == "salir":
                        bucle_lista = False
                        print("saliendo...\n")
                    else:
                        datos_json.append(clave_input)
                        valor_input=input(f"dato guardado, ahora digite el siguiente dato o escriba 'salir' para salir: ")
                        if valor_input == "salir":
                            bucle_lista = False
                            print("saliendo...\n") 
                        else:
                            try:
                                if os.path.exists (nombre_archivo+".json"):
                                    with open(nombre_archivo + ".json", "r", encoding="utf-8") as archivo:
                                        lista_estudiante = json.load(archivo)
                                    with open(nombre_archivo + ".json", "w", encoding="utf-8") as archivo:
                                        json.dump(datos_json, archivo, indent=4)
                                        print("tu archivo json ha sido generado con exito!")
                                        break
                            except Exception as e:
                                print("error al guardar el JSON", e)  
                                 #datos[clave] = valor
                            

