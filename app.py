#crear un programa que permita al usuario generar archivos JSON 
import os
import json
from pathlib import Path
from Metodos import Objeto_Clase
from Metodos import Lista

running = True
bool1 = True
bool2 = True
nombre_guardado = False


while running:
    print("Bienvenido a el generador de archivos JSON")
    if nombre_guardado == False:
        nombre_archivo =input("Escribe el nombre del programa: ")
        print("El nombre del programa ha sido guardado...")
        nombre_guardado = True
    else:    
        while bool1:
                selection = input("escribe objeto o lista de acuerdo a el que utilizarás:  ")
                if selection == "objeto":
                    objeto = Objeto_Clase(nombre_archivo)
                    print("\nhas elegido inciar con un objeto")
                    bucle_objeto = True
                    while bucle_objeto == True:
                        clave_input=input("digite la clave o escriba 'salir': ")
                        if clave_input.lower() == "salir":
                            bucle_objeto=False
                            print("saliendo...\n")
                            break
                        else:
                            clave = clave_input
                            valor_input=input(f"Clave guardada, ahora digite el valor para '{clave}' o escriba 'salir' para salir: ")
                            if valor_input == "salir":
                                bool1 = False
                                bucle_objeto=False
                                print("saliendo...\n") 
                                break
                            else:
                                valor = valor_input
                                objeto.agregar_objetos(clave_input,valor_input)

                else:
                    print("has elegido inciar con una lista")
                    lista = []
                    bucle_lista = True
                    lista = Lista(nombre_archivo)
                    nombre_lista=input("digite el nombre de la lista: ")
                    print("el nombre de la lista ha sido guardado")
                    while bucle_lista == True:
                        clave_input=input("escribe el elemento de la lista a continuación o escriba 'salir' para salir: ")
                        if clave_input == "salir":
                            with open(nombre_archivo + ".json", "w", encoding="utf-8") as archivo:
                                json.dump(lista, archivo, indent=4,ensure_ascii=False)
                                print("tu objeto has sido guardado con exito!")
                                                #datos[clave] = valor


                            bucle_lista = False
                            print("saliendo...\n")
                        else:
                            lista.append(clave_input)
                           
                                #de array a json