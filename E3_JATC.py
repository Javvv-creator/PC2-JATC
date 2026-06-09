# JATC
import pyfiglet

from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Javier")
print(Fore.YELLOW + titulo + Style.BRIGHT)

print(Fore.GREEN + "Texto en color verde")

# Mostrar un titulo
print("\n --- PROGRAMA 3 ---")

# Definicioón de la clase Persona
class Persona:
    def __init__ (self, n, e):
        self.nombre = n # Asigna el nombre recibido
        self.edad = e

    def cumpleaños(self): 
        self.edad += 1 # Incrementa la edad en 1

p = Persona(input("Ingrese nombre: "), int(input("Ingrese edad: ")))

# Llama dos veces al metodo cumpleanos para sumar 2 años
p.cumpleaños()
p.cumpleaños()

# Muestra el resultado con un mensaje bien formado
print(f"{p.nombre} cumple {p.edad} anos")