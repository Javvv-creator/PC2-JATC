# JATC
import pyfiglet

from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Javier")
print(Fore.YELLOW + titulo + Style.BRIGHT)

print(Fore.GREEN + "Texto en color verde")

# Mostrar un titulo
print("\n --- PROGRAMA 1 ---")

# crear una clase alumno con nombre y promedio en python
class alumno: 
    # metodo constructor
        def __init__(self, nombre, promedio):
            #se crea un atributo llamado nombre
            self.nombre = nombre
            # se crea un atributo llamado promedio
            self.promedio = promedio

        #metodo para obtner el nombre del alumno (get)
        def obtenernombre(self) :
            return self.nombre 
        
        # metodo para obtener el promedio de alumno (get)
        def obtenerPromedio(self):
            return self.promedio
        
        # metodo para modificar el promedio del alumno (set)
        def cambiarPromedio (self, nuevoPromedio):
            self.promedio = nuevoPromedio

# se solicita al usuario que ingrese el promedio del alumno
promedio_ingresado = float(input("ingrese el promedio del alumno"))

     # se solicita al usuario que ingrese el nombre del alumno
nombre_ingresado = input("ingrese el nombre del alumno")

    # se crea un objeto de la clase alumno con los datos ingresados por el usuario
alumno1 = alumno(nombre_ingresado, promedio_ingresado)

#se muestra el nombre del alumno
print("nombre del alumno: ", alumno1.obtenerPromedio())

#se muestra el promedio del alumno
print("Promedio del alumno: ", alumno1.obtenerPromedio())

# se solicita un nuevo promedio al usuario para modificar el anterior
nuevo_promedio = float(input("Ingrese un nuevo promedio par el alumno: "))

#se llama al metodo cambiar_promedio para actualizar el promedio
alumno1.cambiarPromedio(nuevo_promedio)

# se muestra
print("Nuevo promedio actualizado: ", alumno1.obtenerPromedio())