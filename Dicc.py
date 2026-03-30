# Ejercicio de crear un diccionario con el nombre de los estudiantes y sus notas, luego sacar el promedio de la clase, 
# mostrar la nota de un estudiante en particular y mostrar un mensaje si 
# el estudiante no existe en el registro.

diccionario_notas = {"Juan": 10, "Maria": 9, "Isaias": 7.3, "Pedro": 8.5}
# Quiero saber la nota de Maria:
print(diccionario_notas["Maria"])
# Quiero conocer un estudiante que no existe:
print(diccionario_notas.get("Sofia",  "No existe ese estudiante en tu registro"))
# Quiero saber cuantos estudiantes tengo registrados:
print(len(diccionario_notas))
# Quiero sacar el promedio de la clase
suma = 0
for i in diccionario_notas:
    suma += diccionario_notas[i]
    
promedio = suma / len(diccionario_notas)
print(f"El promedio de la clase es: {promedio}")