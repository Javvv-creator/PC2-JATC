# JATC
import pyfiglet

from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Javier")
print(Fore.YELLOW + titulo + Style.BRIGHT)

print(Fore.GREEN + "Texto en color verde")

# Mostrar un titulo
print("\n --- PROGRAMA 6 ---")

# Clase Marino
class Marino():
    def hablar(self):
        print("Hola soy un animal marino!")

# clase pulpo y metodo hablar
class Pulpo(Marino):
    def hablar(self):
        print("Hola soy un pulpo!")

# clase foca con metodo hablar
class Foca(Marino):
    def hablar(self, mensaje):
        self.mensaje = mensaje
        print(mensaje)

marino = Marino()
marino.hablar()

pulpo = Pulpo()
pulpo.hablar()

foca = Foca()
foca.hablar("Hola soy una foca!")