class Alumno:
    def __init__(self, matricula, nombre, carrera, calificaciones):
        self.matricula = matricula
        self.nombre = nombre
        self.carrera = carrera
        self.calificaciones = calificaciones

    def calcular_promedio(self):
        if len(self.calificaciones) > 0:
            return sum(self.calificaciones) / len(self.calificaciones)
        return 0

    def imprimir_info(self):
        promedio = self.calcular_promedio()
        print(f"Matrícula: {self.matricula}")
        print(f"Nombre: {self.nombre}")
        print(f"Carrera: {self.carrera}")
        print(f"Calificaciones: {self.calificaciones}")
        print(f"Promedio: {promedio:.2f}")

lista_alumnos = []

def buscar_alumno(matricula):
    for index, alumno in enumerate(lista_alumnos):
        if alumno.matricula == matricula:
            return index
    return -1

while True:
    print("1. Agregar Alumno")
    print("2. Mostrar info del alumno")
    print("3. Modificar alumno")
    print("4. Eliminar alumno")
    print("5. Mostrar todos los alumnos")
    print("6. Salir")
    
    opcion = int(input("Elige una opción: "))
    
    if opcion == 1:
        matricula = input("Matrícula: ")
        nombre = input("Nombre: ")
        carrera = input("Carrera: ")
        calificaciones = list(map(int, input("Ingresa las calificaciones separadas por espacio: ").split()))
        alumno = Alumno(matricula, nombre, carrera, calificaciones)
        lista_alumnos.append(alumno)
        print("Alumno agregado correctamente.")
    
    elif opcion == 2:
        matricula = input("Ingresa la matrícula del alumno: ")
        index = buscar_alumno(matricula)
        if index != -1:
            lista_alumnos[index].imprimir_info()
        else:
            print("Alumno no encontrado.")
    
    elif opcion == 3:
        matricula = input("Ingresa la matrícula del alumno a modificar: ")
        index = buscar_alumno(matricula)
        if index != -1:
            print("Ingresa los nuevos datos del alumno:")
            lista_alumnos[index].nombre = input("Nuevo nombre: ")
            lista_alumnos[index].carrera = input("Nueva carrera: ")
            lista_alumnos[index].calificaciones = list(map(int, input("Nuevas calificaciones separadas por espacio: ").split()))
            print("Alumno modificado correctamente.")
        else:
            print("Alumno no encontrado.")
    
    elif opcion == 4:
        matricula = input("Ingresa la matrícula del alumno a eliminar: ")
        index = buscar_alumno(matricula)
        if index != -1:
            lista_alumnos.pop(index)
            print("Alumno eliminado correctamente.")
        else:
            print("Alumno no encontrado.")
    
    elif opcion == 5:
        if lista_alumnos:
            for alumno in lista_alumnos:
                alumno.imprimir_info()
                print("-")
        else:
            print("No hay alumnos registrados.")
    
    elif opcion == 6:
        print("Saliendo del programa...")
        break
    
    else:
        print("Opción no válida, intenta de nuevo.")
