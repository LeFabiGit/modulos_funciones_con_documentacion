"""Módulo: validaciones
Contiene funciones para validar mayoría de edad para votar,
verificar si un texto es palíndromo y comprobar el formato básico de un email.
"""


def puede_votar(edad):
  """Devuelve True si la edad es mayor o igual a 18, False en caso contrario."""
  if edad >= 18:
    return True
  else:
    return False


def es_palindromo(texto):
  """Devuelve True si el texto es palíndromo, ignorando espacios y mayúsculas."""
  # Quitamos espacios y pasamos todo a minúsculas
  texto_limpio = texto.replace(" ", "").lower()

  # Invertimos el texto usando un ciclo for
  invertido = ""
  for letra in texto_limpio:
    invertido = letra + invertido

  if texto_limpio == invertido:
    return True
  else:
    return False


def es_email_valido(email):
  """Devuelve True si el email tiene un formato básico válido (usuario@dominio.com)."""
  # Verificamos que no tenga espacios y que tenga exactamente un '@'
  if " " in email or email.count("@") != 1:
    return False

  # Separamos lo que va antes y después del '@'
  partes = email.split("@")
  usuario = partes[0]
  dominio = partes[1]

  # Revisamos que haya texto antes del '@' y que el dominio tenga al menos un punto
  if len(usuario) > 0 and "." in dominio:
    # Evitamos que el punto esté justo al inicio o al final del dominio
    if not dominio.startswith(".") and not dominio.endswith("."):
      return True

  return False