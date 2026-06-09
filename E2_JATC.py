# JATC
import pyfiglet

from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Javier")
print(Fore.YELLOW + titulo + Style.BRIGHT)

print(Fore.GREEN + "Texto en color verde")

# Mostrar un titulo
print("\n --- PROGRAMA 2 ---")

# crear clase estudiante
class Estudiante():

    # metodo constructor
    def __init__(self, nombre, nota):
        self.nombre = nombre
        self.nota = nota

    # metodo imprimir
    def imprimir(self):
        print(f"Nombre: {self.nombre} \nNota: {self.nota}")

    # metodo resultados
    def resultados(self): 
        if self.nota >= 60:
            print("Has aprobado!")
        else:
            print("has reprobado!")

# crear primer objeto estudiante
estudiante1 = Estudiante(nombre ="Javier", nota = 60)
estudiante1.imprimir()
estudiante1.resultados()

