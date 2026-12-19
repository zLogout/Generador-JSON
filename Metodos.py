import os
import json
from pathlib import Path

class Objeto_Clase:
    def __init__(self, nombre_archivo):
        self.nombre_archivo = nombre_archivo
        self.datos = {}

    def agregar_objetos(self,clave,valor):
        self.datos[clave] = valor
        with open(self.nombre_archivo + ".json", "w", encoding="utf-8") as archivo:
            json.dump(self.datos, archivo, indent=4)
            print("tu objeto has sido guardado con exito!")
                    #datos[clave] = valor

class Lista:
    def __init__(self, nombre_archivo):
            self.nombre_archivo = nombre_archivo
            self.datos = []

    def agregar_lista(self,valor):
        self.datos.append(valor)
        if os.path.exists(self.nombre_archivo):
            with open(self.nombre_archivo, "r", encoding="utf-8") as archivo:
                try:
                    Lista = json.load(archivo)
                except json.JSONDecodeError:
                    lista = [] # Si el archivo está vacío o dañado, inicia una lista nueva
        else:
            datos = []
        with open(self.nombre_archivo + ".json", "w", encoding="utf-8") as archivo:
                        json.dump(self.valor, archivo, indent=4)
                        print("tu objeto has sido guardado con exito!")
                            #datos[clave] = valor    
        