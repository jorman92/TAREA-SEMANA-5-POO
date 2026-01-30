# ============================================================
# Programa: Calculadora de Áreas de Figuras Geométricas
# Descripción: Este programa permite calcular el área de un
#              círculo, rectángulo o triángulo según la 
#              elección del usuario.
# Autor: Yorman Hurtado
# Fecha: 11/01/2026 (tarea atrasada)
# ============================================================

# Importamos la librería math para usar el valor de PI
import math

def mostrar_menu():
    """Muestra el menú de opciones al usuario."""
    print("\n===== CALCULADORA DE ÁREAS =====")
    print("1. Círculo")
    print("2. Rectángulo")
    print("3. Triángulo")
    print("4. Salir")

def calcular_area_circulo(radio):
    """Calcula el área de un círculo dado su radio."""
    # Fórmula: A = π * r²
    area = math.pi * (radio ** 2)
    return area

def calcular_area_rectangulo(base, altura):
    """Calcula el área de un rectángulo dada su base y altura."""
    # Fórmula: A = base * altura
    area = base * altura
    return area

def calcular_area_triangulo(base, altura):
    """Calcula el área de un triángulo dada su base y altura."""
    # Fórmula: A = (base * altura) / 2
    area = (base * altura) / 2
    return area

def main():
    """Función principal del programa."""
    # Variable booleana para controlar el ciclo del programa
    programa_activo = True
    
    # Variable string para el nombre del usuario
    nombre_usuario = input("Ingresa tu nombre: ")
    print(f"¡Bienvenido/a, {nombre_usuario}!")
    
    while programa_activo:
        mostrar_menu()
        
        # Variable string para la opción seleccionada
        opcion = input("\nSelecciona una opción (1-4): ")
        
        if opcion == "1":
            # Cálculo del área del círculo
            # Variable float para el radio
            radio = float(input("Ingresa el radio del círculo: "))
            
            # Validamos que el radio sea positivo
            if radio > 0:
                resultado = calcular_area_circulo(radio)
                print(f"El área del círculo es: {resultado:.2f} unidades cuadradas")
            else:
                print("Error: El radio debe ser un número positivo.")
                
        elif opcion == "2":
            # Cálculo del área del rectángulo
            # Variables float para base y altura
            base = float(input("Ingresa la base del rectángulo: "))
            altura = float(input("Ingresa la altura del rectángulo: "))
            
            # Validamos que los valores sean positivos
            if base > 0 and altura > 0:
                resultado = calcular_area_rectangulo(base, altura)
                print(f"El área del rectángulo es: {resultado:.2f} unidades cuadradas")
            else:
                print("Error: La base y altura deben ser números positivos.")
                
        elif opcion == "3":
            # Cálculo del área del triángulo
            # Variables float para base y altura
            base = float(input("Ingresa la base del triángulo: "))
            altura = float(input("Ingresa la altura del triángulo: "))
            
            # Validamos que los valores sean positivos
            if base > 0 and altura > 0:
                resultado = calcular_area_triangulo(base, altura)
                print(f"El área del triángulo es: {resultado:.2f} unidades cuadradas")
            else:
                print("Error: La base y altura deben ser números positivos.")
                
        elif opcion == "4":
            # Cambiamos la variable booleana para salir del ciclo
            programa_activo = False
            print(f"\n¡Hasta luego, {nombre_usuario}! Gracias por usar el programa.")
            
        else:
            print("Opción no válida. Por favor, selecciona una opción del 1 al 4.")

# Punto de entrada del programa
if __name__ == "__main__":
    main()