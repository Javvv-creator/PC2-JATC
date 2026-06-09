# JATC
import pyfiglet

from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Javier")
print(Fore.YELLOW + titulo + Style.BRIGHT)

print(Fore.GREEN + "Texto en color verde")

# Mostrar un titulo
print("\n --- PROGRAMA 5 ---")
# Clase Fabrica
class Fabrica(): 
    def __init__ (self, llantas, color, precio):
        self._llantas = llantas
        self._color = color
        self._precio = precio

# clase Moto con metodo cantidad
class Moto(Fabrica):
    def cantidad(self):
        print("La cantidad de llantas: {}\nEl color es: {}\nEl precio es: {}".format(
            self._llantas, self._color, self._precio))

# Clase Carro con metodo  cantidad
class Carro(Fabrica):
    def cantidad(self):
        print("La cantidad de llantas: {}\nEl color es: {}\nEl precio es: {}".format(
            self._llantas, self._color, self._precio))

# crear objeto tipo moto
print("OBJETO MOTO")
moto = Moto(llantas=2,color="gris",precio="Q200")
moto.cantidad()

# crear objeto tipo caroo
print("OBJETO CARRO")
carro = Carro(llantas=4, color="Negro", precio="Q600")
carro.cantidad()