import os
os.system("cls")
import time

nombre = input("ingrese su nombre: \n")
NOTA_MINIMA_APROBACION = 4.0
NOTA_MAXIMA = 7.0
NOTA_MINIMA = 1.0

try:
    nota1 = float(input("Ingrese la primera nota: \n"))
    nota2 = float(input("Ingrese la segunda nota: \n"))
    nota3 = float(input("Ingrese la tercera nota: \n"))
    
    if nota1 >= NOTA_MINIMA and nota1 <= NOTA_MAXIMA and nota2 >= NOTA_MINIMA and nota2 <= NOTA_MAXIMA and nota3 >= NOTA_MINIMA and nota3 <= NOTA_MAXIMA:
        
        promedio = (nota1 + nota2 + nota3)/3
    
        if promedio >= NOTA_MINIMA_APROBACION:
            estado = "Aprobado"
            time.sleep(0.3)
            print(f"Nombre: {nombre}\n")
            time.sleep(0.3)
            print(f"Su promedio es: {promedio}\n")
            time.sleep(0.3)
            print(f"estado: {estado}\n")
        elif promedio < NOTA_MINIMA and promedio > 3.5:
            estado = "Recuperación"
            time.sleep(0.3)
            print(f"Nombre: {nombre}\n")
            time.sleep(0.3)
            print(f"Su promedio es: {promedio}\n")
            time.sleep(0.3)
            print(f"estado: {estado}\n")
        else: 
            estado = "Reprobado"
            time.sleep(0.3)
            print(f"Nombre: {nombre}\n")
            time.sleep(0.3)
            print(f"Su promedio es: {promedio}\n")
            time.sleep(0.3)
            print(f"estado: {estado}\n")
    else: 
        print("Alguna nota no fue correctamente ingresada")
except:
    print("El valor nota debe ser numerico")