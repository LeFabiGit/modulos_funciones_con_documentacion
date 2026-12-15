"""Programa principal (main.py)
Integra los módulos matematicas y validaciones mediante un menú interactivo
para probar todas las funciones desde la consola.
"""

import matematicas
import validaciones

while True:
  print("\n=== MENÚ PRINCIPAL ===")
  print("1. Área y perímetro de un círculo")
  print("2. Verificar si un número es primo")
  print("3. Calcular factorial")
  print("4. Validar si puede votar")
  print("5. Verificar si un texto es palíndromo")
  print("6. Validar correo electrónico")
  print("7. Salir")

  opcion = input("Elige una opción: ")

  if opcion == "1":
    radio = float(input("Ingresa el radio del círculo: "))
    print("Área:", round(matematicas.area_circulo(radio), 2))
    print("Perímetro:", round(matematicas.perimetro_circulo(radio), 2))

  elif opcion == "2":
    num = int(input("Ingresa un número entero: "))
    if matematicas.es_primo(num):
      print(f"El número {num} SÍ es primo.")
    else:
      print(f"El número {num} NO es primo.")

  elif opcion == "3":
    num = int(input("Ingresa un número entero positivo: "))
    res = matematicas.factorial(num)
    if res is not None:
      print(f"El factorial de {num} es: {res}")
    else:
      print("No existe factorial de números negativos.")

  elif opcion == "4":
    edad = int(input("Ingresa tu edad: "))
    if validaciones.puede_votar(edad):
      print("Sí puedes votar.")
    else:
      print("Aún no puedes votar.")

  elif opcion == "5":
    frase = input("Ingresa una palabra o frase: ")
    if validaciones.es_palindromo(frase):
      print("El texto SÍ es un palíndromo.")
    else:
      print("El texto NO es un palíndromo.")

  elif opcion == "6":
    correo = input("Ingresa un correo electrónico: ")
    if validaciones.es_email_valido(correo):
      print("El correo tiene un formato válido.")
    else:
      print("El correo NO es válido.")

  elif opcion == "7":
    print("Saliendo del programa...")
    break

  else:
    print("Opción no válida, intenta de nuevo.")