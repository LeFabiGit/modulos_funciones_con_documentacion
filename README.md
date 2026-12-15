# Módulos de funciones con documentación

Este proyecto aplica la modularización en Python separando funciones matemáticas y de validación de datos en módulos independientes, integrados dentro de un programa principal.

## Estructura del Proyecto

```text
proyecto_funciones/
│
├── matematicas.py      # Módulo con funciones matemáticas
├── validaciones.py     # Módulo con funciones de validación
├── main.py             # Programa principal con menú interactivo
└── README.md           # Documentación del proyecto
```

## Módulos y Funciones

### `matematicas.py`
* `area_circulo(radio)`: Calcula el área de un círculo.
* `perimetro_circulo(radio)`: Calcula el perímetro de un círculo.
* `es_primo(n)`: Verifica si un número entero es primo.
* `factorial(n)`: Calcula el factorial de un número entero positivo.

### `validaciones.py`
* `puede_votar(edad)`: Comprueba si la edad es mayor o igual a 18 años.
* `es_palindromo(texto)`: Verifica si una palabra o frase se lee igual al derecho y al revés.
* `es_email_valido(email)`: Valida el formato básico de un correo electrónico.
