# Generador de archivos JSON

Programa de consola escrito en Python para guardar datos en archivos JSON.

## Requisitos

- Python 3
- No requiere instalar paquetes adicionales; usa la biblioteca estándar.

## Ejecución

Abre una terminal en la carpeta del proyecto y ejecuta:

```powershell
python app.py
```

Escribe un nombre para el archivo cuando el programa lo solicite. La extensión
`.json` se agrega automáticamente y el archivo se guarda en la carpeta desde
la que se ejecuta el programa.

## Estructura

- `app.py`: interfaz de consola para solicitar el nombre y los datos.
- `Metodos.py`: contiene `Objeto_Clase` y `Lista`, que guardan datos en formato
  JSON.

Los valores leídos con `input()` se guardan como texto. En el modo objeto, se
ingresan pares de clave y valor. Escribe `salir` para dejar de ingresar datos.

## Estado actual

La opción de objeto usa `Objeto_Clase.agregar_objetos` para guardar los datos.
La opción de lista aún no está conectada correctamente en `app.py`: el ciclo
que la contiene está dentro del `else` de otro ciclo, y se llama al método de
`Lista` sin crear una instancia. Por tanto, esa opción no guarda la lista como
se espera.

Además, el ciclo principal no tiene una condición que lo detenga y `bool1` no
se reinicia para una nueva ejecución. El programa puede volver a solicitar el
nombre indefinidamente después de salir del ingreso de datos.