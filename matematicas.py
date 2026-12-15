"""Módulo: funciones matemáticas 
Contiene funciones básicas para calcular área y perímetro de un círculo,
verificar si un número es primo y obtener el factorial de un número.
"""


def area_circulo(radio):
  """Calcula y devuelve el área de un círculo dado su radio."""
  pi = 3.1416
  area = pi * (radio * radio)
  return area


def perimetro_circulo(radio):
  """Calcula y devuelve el perímetro de un círculo dado su radio."""
  pi = 3.1416
  perimetro = 2 * pi * radio
  return perimetro


def es_primo(n):
  """Devuelve True si el número n es primo, o False en caso contrario."""
  if n <= 1:
    return False

  for i in range(2, n):
    if n % i == 0:
      return False

  return True


def factorial(n):
  """Calcula y devuelve el factorial de un número entero positivo n."""
  if n < 0:
    return None

  resultado = 1
  for i in range(1, n + 1):
    resultado = resultado * i

  return resultado