import os
import json

def guardar_estudiante_json(nombre, nota):

    nuevoEstudiante = {
        "nombre": nombre,
        "nota": nota
    }
    lista_estudiante = []

    try:
        #si el archivo ya existe y tiene data, lo cargo lo leo y le adiciono con Append lo que este ingresando nuevo por la funcion
    
        if os.path.exists ("estudiantes.json"):
            with open("estudiantes.json", "r") as archivoJson:
                lista_estudiante = json.load(archivoJson)
        #a;adimos nuevos datos al json
        lista_estudiante.append(nuevoEstudiante)

        with open("estudiantes.json", "w") as archivo:
            json.dump(lista_estudiante, archivo, indent= 4)

        print("estudiante", nombre," guardado correctamente en JSON")

    except Exception as e:
        print("error al guardar el JSON", e)

#####################################################################

#guardar_estudiante_json("andrea", 3.2)

guardar_estudiante_json("sara", 2.1)