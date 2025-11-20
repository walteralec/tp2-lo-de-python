

import math

# PARTE A – HOLA MUNDO Y VARIABLES


def parte_a():
    while True:
        print("\n--- PARTE A — Hola Mundo y Variables ---")
        print("1. Imprimir 'Hola Python'")
        print("2. Declarar variables con distintos tipos")
        print("3. Mostrar el tipo de cada variable")
        print("4. Volver al menú principal")

        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            print("Hola Python")

        elif opcion == "2":
            # Diferentes tipos de variables
            texto = "Hola"            # str
            numero_entero = 10        # int
            numero_decimal = 3.14     # float
            booleano = True           # bool
            nada = None               # None

            print("\nVariables declaradas:")
            print(texto, numero_entero, numero_decimal, booleano, nada)

        elif opcion == "3":
            texto = "Hola"
            numero_entero = 10
            numero_decimal = 3.14
            booleano = True
            nada = None

            print("\nTipos de variables:")
            print(type(texto))
            print(type(numero_entero))
            print(type(numero_decimal))
            print(type(booleano))
            print(type(nada))

        elif opcion == "4":
            break
        else:
            print("Opción inválida.")

# PARTE B – CONTROL DE FLUJO


def parte_b():
    while True:
        print("\n--- PARTE B — Control de Flujo ---")
        print("4. Número par o impar")
        print("5. Clasificación de edad")
        print("6. Volver al menú principal")

        opcion = input("Selecciona una opción: ")

        if opcion == "4":
            num = int(input("Ingresá un número: "))
            if num % 2 == 0:
                print("Es par")
            else:
                print("Es impar")

        elif opcion == "5":
            edad = int(input("Ingresá la edad: "))
            if edad >= 0 and edad <= 11:
                print("Niño")
            elif edad <= 17:
                print("Adolescente")
            else:
                print("Adulto")

        elif opcion == "6":
            break
        else:
            print("Opción inválida.")



# PARTE C – FUNCIONES


def area_circulo(radio):
    return math.pi * (radio ** 2)

def sumar_lista(lista):
    return sum(lista)

def parte_c():
    while True:
        print("\n--- PARTE C — Funciones ---")
        print("6. Calcular área de un círculo")
        print("7. Sumar elementos de una lista")
        print("8. Volver al menú principal")

        opcion = input("Selecciona una opción: ")

        if opcion == "6":
            r = float(input("Radio del círculo: "))
            print("Área:", area_circulo(r))

        elif opcion == "7":
            numeros = [1, 2, 3, 4, 5]
            print("Lista:", numeros)
            print("Suma:", sumar_lista(numeros))

        elif opcion == "8":
            break
        else:
            print("Opción inválida.")


# PARTE D – ESTRUCTURAS DE DATOS


def parte_d():
    while True:
        print("\n--- PARTE D — Estructuras de Datos ---")
        print("8. Lista de lenguajes y recorrido")
        print("9. Diccionario de usuario")
        print("10. Volver al menú principal")

        opcion = input("Selecciona una opción: ")

        if opcion == "8":
            lenguajes = ["Python", "Java", "JavaScript", "C++"]
            print("\nLenguajes:")
            for lang in lenguajes:
                print("-", lang)

        elif opcion == "9":
            usuario = {
                "nombre": "Juan",
                "edad": 20,
                "email": "juan@example.com"
            }
            print("\nDiccionario usuario:")
            print(usuario)

        elif opcion == "10":
            break
        else:
            print("Opción inválida.")


# PARTE E – PROGRAMACIÓN ORIENTADA A OBJETOS

class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def saludar(self):
        print(f"Hola, soy {self.nombre} y tengo {self.edad} años.")

def parte_e():
    while True:
        print("\n--- PARTE E — POO ---")
        print("10. Crear clase Persona")
        print("11. Instanciar Persona y saludar")
        print("12. Volver al menú principal")

        opcion = input("Selecciona una opción: ")

        if opcion == "10":
            print("Clase Persona creada (ver código).")

        elif opcion == "11":
            persona = Persona("Alec", 17)
            persona.saludar()

        elif opcion == "12":
            break
        else:
            print("Opción inválida.")



# MENÚ PRINCIPAL

def menu_principal():
    while True:
        print("\n===== MENÚ PRINCIPAL =====")
        print("A. Parte A — Hola Mundo y Variables")
        print("B. Parte B — Control de Flujo")
        print("C. Parte C — Funciones")
        print("D. Parte D — Estructuras de Datos")
        print("E. Parte E — POO")
        print("S. Salir")

        opcion = input("Selecciona una opción: ").upper()

        if opcion == "A":
            parte_a()
        elif opcion == "B":
            parte_b()
        elif opcion == "C":
            parte_c()
        elif opcion == "D":
            parte_d()
        elif opcion == "E":
            parte_e()
        elif opcion == "S":
            print("Saliendo del programa...")
            break
        else:
            print("Opción inválida.")


# Ejecutar programa
if __name__ == "__main__":
    menu_principal()
