import os
import json
from pathlib import Path

class Objeto_Clase:
    def __init__(self, nombre_archivo):
        if not nombre_archivo.endswith(".json"):
            nombre_archivo += ".json"

        self.nombre_archivo = nombre_archivo
        self.datos = {}

    def agregar_objetos(self,clave,valor):
        if os.path.exists(self.nombre_archivo):
            with open(self.nombre_archivo, "r", encoding="utf-8") as archivo:
                self.datos = json.load(archivo)
        else:
            datos = []
        with open(self.nombre_archivo, "w", encoding="utf-8") as archivo:
            self.datos[clave] = valor
            json.dump(self.datos, archivo, indent=4)
            print("tu objeto has sido guardado con exito!")
                    #datos[clave] = valor

class Lista:
    def __init__(self, nombre_archivo):
            if not nombre_archivo.endswith(".json"):
                nombre_archivo += ".json"
            self.nombre_archivo = nombre_archivo
            self.datos = []

    def agregar_lista(self,valor):
        if os.path.exists(self.nombre_archivo):
            with open(self.nombre_archivo, "r", encoding="utf-8") as archivo:
                try:
                    archivo = json.load(archivo)
                except json.JSONDecodeError:
                    archivo = [] # Si el archivo está vacío o dañado, inicia una lista nueva
        else:
            datos = []
        with open(self.nombre_archivo, "w", encoding="utf-8") as archivo:
                        self.datos.append(valor)
                        json.dump(valor, archivo, indent=4)
                        print("tu objeto has sido guardado con exito!")
                            #datos[clave] = valor    
        