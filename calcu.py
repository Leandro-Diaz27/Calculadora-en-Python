import math
import os

class Calculadora:
    def __init__(self):
        self.historial = []
    
    def limpiar_pantalla(self):
        """Limpia la pantalla de la consola"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def mostrar_menu(self):
        """Muestra el menú principal de la calculadora"""
        print("=" * 50)
        print("           CALCULADORA PYTHON")
        print("=" * 50)
        print("1. Suma")
        print("2. Resta")
        print("3. Multiplicación")
        print("4. División")
        print("5. Potencia")
        print("6. Raíz cuadrada")
        print("7. Porcentaje")
        print("8. Ver historial")
        print("9. Limpiar historial")
        print("0. Salir")
        print("=" * 50)
    
    def obtener_numero(self, mensaje):
        """Obtiene un número válido del usuario"""
        while True:
            try:
                numero = float(input(mensaje))
                return numero
            except ValueError:
                print("❌ Error: Por favor ingresa un número válido.")
    
    def suma(self):
        """Realiza la operación de suma"""
        print("\n🔢 SUMA")
        print("-" * 20)
        num1 = self.obtener_numero("Ingresa el primer número: ")
        num2 = self.obtener_numero("Ingresa el segundo número: ")
        resultado = num1 + num2
        operacion = f"{num1} + {num2} = {resultado}"
        print(f"\n✅ Resultado: {operacion}")
        self.historial.append(operacion)
        return resultado
    
    def resta(self):
        """Realiza la operación de resta"""
        print("\n🔢 RESTA")
        print("-" * 20)
        num1 = self.obtener_numero("Ingresa el primer número: ")
        num2 = self.obtener_numero("Ingresa el segundo número: ")
        resultado = num1 - num2
        operacion = f"{num1} - {num2} = {resultado}"
        print(f"\n✅ Resultado: {operacion}")
        self.historial.append(operacion)
        return resultado
    
    def multiplicacion(self):
        """Realiza la operación de multiplicación"""
        print("\n🔢 MULTIPLICACIÓN")
        print("-" * 20)
        num1 = self.obtener_numero("Ingresa el primer número: ")
        num2 = self.obtener_numero("Ingresa el segundo número: ")
        resultado = num1 * num2
        operacion = f"{num1} × {num2} = {resultado}"
        print(f"\n✅ Resultado: {operacion}")
        self.historial.append(operacion)
        return resultado
    
    def division(self):
        """Realiza la operación de división"""
        print("\n🔢 DIVISIÓN")
        print("-" * 20)
        num1 = self.obtener_numero("Ingresa el dividendo: ")
        num2 = self.obtener_numero("Ingresa el divisor: ")
        
        if num2 == 0:
            print("❌ Error: No se puede dividir por cero.")
            return None
        
        resultado = num1 / num2
        operacion = f"{num1} ÷ {num2} = {resultado}"
        print(f"\n✅ Resultado: {operacion}")
        self.historial.append(operacion)
        return resultado
    
    def potencia(self):
        """Realiza la operación de potencia"""
        print("\n🔢 POTENCIA")
        print("-" * 20)
        base = self.obtener_numero("Ingresa la base: ")
        exponente = self.obtener_numero("Ingresa el exponente: ")
        resultado = base ** exponente
        operacion = f"{base}^{exponente} = {resultado}"
        print(f"\n✅ Resultado: {operacion}")
        self.historial.append(operacion)
        return resultado
    
    def raiz_cuadrada(self):
        """Realiza la operación de raíz cuadrada"""
        print("\n🔢 RAÍZ CUADRADA")
        print("-" * 20)
        numero = self.obtener_numero("Ingresa el número: ")
        
        if numero < 0:
            print("❌ Error: No se puede calcular la raíz cuadrada de un número negativo.")
            return None
        
        resultado = math.sqrt(numero)
        operacion = f"√{numero} = {resultado}"
        print(f"\n✅ Resultado: {operacion}")
        self.historial.append(operacion)
        return resultado
    
    def porcentaje(self):
        """Calcula el porcentaje de un número"""
        print("\n🔢 PORCENTAJE")
        print("-" * 20)
        numero = self.obtener_numero("Ingresa el número: ")
        porcentaje = self.obtener_numero("Ingresa el porcentaje: ")
        resultado = (numero * porcentaje) / 100
        operacion = f"{porcentaje}% de {numero} = {resultado}"
        print(f"\n✅ Resultado: {operacion}")
        self.historial.append(operacion)
        return resultado
    
    def mostrar_historial(self):
        """Muestra el historial de operaciones"""
        print("\n📋 HISTORIAL DE OPERACIONES")
        print("-" * 30)
        if not self.historial:
            print("No hay operaciones en el historial.")
        else:
            for i, operacion in enumerate(self.historial, 1):
                print(f"{i}. {operacion}")
    
    def limpiar_historial(self):
        """Limpia el historial de operaciones"""
        self.historial.clear()
        print("\n✅ Historial limpiado correctamente.")
    
    def ejecutar(self):
        """Función principal que ejecuta la calculadora"""
        while True:
            self.limpiar_pantalla()
            self.mostrar_menu()
            
            try:
                opcion = input("\nSelecciona una opción (0-9): ")
                
                if opcion == "0":
                    print("\n👋 ¡Hasta luego! Gracias por usar la calculadora.")
                    break
                elif opcion == "1":
                    self.suma()
                elif opcion == "2":
                    self.resta()
                elif opcion == "3":
                    self.multiplicacion()
                elif opcion == "4":
                    self.division()
                elif opcion == "5":
                    self.potencia()
                elif opcion == "6":
                    self.raiz_cuadrada()
                elif opcion == "7":
                    self.porcentaje()
                elif opcion == "8":
                    self.mostrar_historial()
                elif opcion == "9":
                    self.limpiar_historial()
                else:
                    print("❌ Opción no válida. Por favor selecciona una opción del 0 al 9.")
                
                if opcion in ["1", "2", "3", "4", "5", "6", "7"]:
                    input("\nPresiona Enter para continuar...")
                elif opcion in ["8", "9"]:
                    input("\nPresiona Enter para volver al menú...")
                    
            except KeyboardInterrupt:
                print("\n\n👋 ¡Hasta luego! Gracias por usar la calculadora.")
                break
            except Exception as e:
                print(f"\n❌ Error inesperado: {e}")
                input("Presiona Enter para continuar...")

def main():
    """Función principal del programa"""
    calculadora = Calculadora()
    calculadora.ejecutar()

if __name__ == "__main__":
    main()
