# -*- coding: utf-8 -*-
# tarea_diccionarios.py
# Tarea: Trabajando con Diccionarios en Python
# Autor: (ficticio) Alejandro García
# Descripción: Este script muestra paso a paso cómo crear y manipular un diccionario
#              según las instrucciones de la tarea.

# --- Paso 1: Crear el diccionario con las claves solicitadas ---
informacion_personal = {
    "nombre": "Alejandro García",   # nombre ficticio
    "edad": 28,                     # edad ficticia
    "ciudad": "Quito",              # ciudad inicial
    "profesion": "Estudiante"       # profesión inicial (se actualizará más adelante)
}

print("Paso 1 - Diccionario inicial:")
print(informacion_personal)
print("\n" + "-"*60 + "\n")

# --- Paso 2: Acceder y modificar el valor de 'ciudad' ---
print("Paso 2 - Accedemos al valor de 'ciudad' y lo modificamos:")
print("Ciudad actual:", informacion_personal["ciudad"])
# Modificamos la ciudad
informacion_personal["ciudad"] = "Guayaquil"
print("Ciudad modificada a:", informacion_personal["ciudad"])
print("\n" + "-"*60 + "\n")

# --- Paso 3: Agregar/actualizar la clave 'profesion' ---
print("Paso 3 - Agregar o actualizar la clave 'profesion':")
# Si no existiera, esta línea la agregaría; si ya existe, la actualiza.
informacion_personal["profesion"] = "Ingeniera de software"
print("Profesión actualizada a:", informacion_personal["profesion"])
print("\n" + "-"*60 + "\n")

# --- Paso 4: Verificar existencia de 'telefono' y agregar si no existe ---
print("Paso 4 - Verificar si la clave 'telefono' existe:")
if "telefono" in informacion_personal:
    print("La clave 'telefono' ya existe:", informacion_personal["telefono"])
else:
    # Añadimos un número ficticio (formato internacional de Ecuador +593...)
    informacion_personal["telefono"] = "+593912345678"
    print("Se agregó 'telefono' con valor ficticio:", informacion_personal["telefono"])
print("\n" + "-"*60 + "\n")

# --- Paso 5: Eliminar la clave 'edad' ---
print("Paso 5 - Eliminar la clave 'edad' (si existe):")
if "edad" in informacion_personal:
    del informacion_personal["edad"]
    print("Clave 'edad' eliminada.")
else:
    print("La clave 'edad' no existe; no hay nada que eliminar.")
print("\n" + "-"*60 + "\n")

# --- Paso 6: Imprimir el diccionario final ---
print("Paso 6 - Diccionario final resultante:")
print(informacion_personal)

