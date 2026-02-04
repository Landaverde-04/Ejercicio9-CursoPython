try:
    numero = int(input("Ingrese un número entero: "))
    print(f"El número ingresado es: {numero}")
except:
    print("Error: Debe ingresar un número entero válido.")
finally:
    print("Fin de la ejecución.")
