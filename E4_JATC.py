# JATC
import pyfiglet

from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Javier")
print(Fore.YELLOW + titulo + Style.BRIGHT)

print(Fore.GREEN + "Texto en color verde")

# Mostrar un titulo
print("\n --- PROGRAMA 4 ---")
class Calculadora():
    def __init__ (self, num1, num2):
        self._num1 = num1 # Almacena el primer numero
        self._num2 = num2 # Almacena

    # metodo suma
    def suma(self):
        resultado = self._num1 + self ._num2 # Suma los dos numeros
        print(f"El resultado de la suna es: {self ._num1} + {self._num2} = {resultado}")

    # metodo resta
    def resta(self):
        resultado = self._num1 - self ._num2 # Resta los dos numeros
        print(f"El resultado de la resta es: {self ._num1} - {self._num2} = {resultado}")

    # metodo division
    def division(self):
        resultado = self._num1 // self ._num2 # Division entera
        print(f"El resultado de la division es: {self ._num1} // {self ._num2} = {resultado}")

    # metodo multiplicacion
    def multiplicacion(self):
        resultado = self._num1 * self ._num2 # Multiplica Los dos numeros
        print(f"El resultado de la multiplicacion es: {self ._num1} * {self._num2} = {resultado}")

# crear objetos y realizar operaciones
# Operacion Suma
operacion = Calculadora(num1=10, num2=10)
operacion.suma()

# Operacion Resta
operacion = Calculadora(num1=10, num2=15)
operacion.resta()

# Operacion Division
operacion = Calculadora(num1=115, num2=13)
operacion.division()

# Operacion Multiplicacion
operacion = Calculadora(num1=18, num2=2)
operacion.multiplicacion()