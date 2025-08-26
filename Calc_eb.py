"""
Calculadora de estadísticas básicas

Descripción: Dada una lista de números ingresados manualmente por el usuario, calcular media, mediana, moda y
desviación estándar.
Retos:
    1. Manejar listas de diferentes tamaños
    2. Validar que los datos sean numéricos
    3. Implementar las formulas matemáticas manualmente (sin usar librerías como statistics)
"""
def obtener_lista_numeros():
    while True:
        try:
            tam_lista = int(input("Ingrese el tamaño de la lista: "))
            if tam_lista == 0:
                return None
            if tam_lista < 0:
                print("El tamaño debe ser un número positivo!")
                continue
            
            numeros = []
            for i in range(tam_lista):
                while True:
                    try:
                        num = float(input(f"Ingrese el {i + 1} número : "))
                        numeros.append(num)
                        break
                    except ValueError:
                        print("Ingrese un valor númerico válido!")
                        
            return numeros
    
        except ValueError:
            print("Ingresa un tamaño válido! (Número entero)")

def calcular_media(numeros):
    """Calcula la media aritmética"""
    return sum(numeros) / len(numeros)

def calcular_mediana(numeros):
    """Calcula mediana"""
    sorted_nums = sorted(numeros)
    n = len(sorted_nums)
    
    if n % 2 == 1:
        return sorted_nums[n // 2]
    else:
        return (sorted_nums[n // 2 -1] + sorted_nums[n // 2]) / 2

def calcular_moda(numeros):
    """Calcula la moda (puede haber múltiples modas)"""
    from collections import Counter
    
    contador = Counter(numeros)
    max_frecuencia = max(contador.values())
    modas = [num for num, freq in contador.items() if freq == max_frecuencia]
    
    if len(modas) == len(numeros):
        return "No hay moda (todos los números son únicos)"
    elif len(modas) == 1:
        return modas[0]
    else:
        return f"Múltiples modas: {modas}"

def calcular_desviacion_estandar(numeros):
    """Calcula la desviación estándar poblacional"""
    media = calcular_media(numeros)
    suma_cuadrados = sum((x - media) ** 2 for x in numeros)
    varianza = suma_cuadrados / len(numeros)
    return varianza ** 0.5

def mostrar_estadistica(numeros):
    """Muestra todas las estadísticas calculadas"""
    print(f"\nLista de números: {numeros}")
    print(f"Media: {calcular_media(numeros):.4f}")
    print(f"Mediana: {calcular_mediana(numeros):.4f}")
    print(f"Moda: {calcular_moda(numeros)}")
    print(f"Desviación estándar: {calcular_desviacion_estandar(numeros):.4f}")

def main():
    """Función principal del programa"""
    print("**__ Calculadora de Estadísticas Básicas __**\n")
    
    while True:
        numeros = obtener_lista_numeros()
        
        if numeros is None:
            print("Gracias por usar la calculadora!")
            break
        
        if len(numeros) == 0:
            print("La lista está vacía. No se pueden calcular estadísticas.")
            continue
        
        mostrar_estadistica(numeros)
        
        #preguntar si desea continuar
        continuar = input("\n¿Desea calcular otra lista (s/n): ").lower()
        if continuar not in ['s', 'si', 'sí', 'yes']:
            print("Gracias por la usar la calculadora!")
            break

if __name__ == "__main__":
    main()