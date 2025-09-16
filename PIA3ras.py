class EMPLEADO:
    def __init__(self, No_empleado, nombre, departamento, salario):
        self.No_empleado = No_empleado
        self.nombre = nombre
        self.departamento = departamento
        self.salario = salario

    def impuesto(self):
        if self.salario >= 3000:
            return self.salario * 0.16
        return 0
    
    def impuestoAplicado(self):
        impuesto = self.impuesto()
        return self.salario - impuesto

    def imprimir_informacion(self):
        impuesto = self.impuesto()
        impuestoAplicado = self.impuestoAplicado()
        print(f"Numero de Empleado: {self.No_empleado}")
        print(f"Nombre del Empleado: {self.nombre}")
        print(f"Departamento: {self.departamento}")
        print(f"Salario: {self.salario}")
        print(f"Impuesto: {impuesto:.2f}")
        print(f"Salario total: {impuestoAplicado:.2f}")


lista_empleados = []

def buscar_empleado(No_empleado):
    for index, empleado in enumerate(lista_empleados):
        if empleado.No_empleado == No_empleado:
            return index
    return -1

while True:
    print("1. Agregar Empleado")
    print("2. Mostrar info del Empleado")
    print("3. Modificar Empleado")
    print("4. Eliminar Empleado")
    print("5. Mostrar todos los Empleados")
    print("6. Salir")
    
    opcion = int(input("Elige una opción: "))
    
    if opcion == 1:
        No_empleado = input("Numero del Empleado: ")
        nombre = input("Nombre del Empleado: ")
        departamento = input("Departamento: ")
        salario = int(input("Ingresa el salario del Empleado: $"))

        empleado = EMPLEADO(No_empleado, nombre, departamento, salario)
        lista_empleados.append(empleado)
        print("Empleado agregado correctamente.")

    elif opcion == 2:
        No_empleado = input("Ingresa el Numero del Empleado: ")
        index = buscar_empleado(No_empleado)
        if index != -1:
            lista_empleados[index].imprimir_informacion()
        else:
            print("Empleado no encontrado.")
    
    elif opcion == 3:
        No_empleado = input("Ingresa el Numero del Empleado: ")
        index = buscar_empleado(No_empleado)
        if index != -1:
            lista_empleados[index].nombre = input("Nuevo Nombre del Empleado: ")
            lista_empleados[index].departamento = input("Nuevo Departamento: ")
            lista_empleados[index].salario = int(input("Nuevo salario: $"))
            print("Empleado modificado correctamente.")
        else:
            print("Empleado no encontrado.")

    elif opcion == 4:
        No_empleado = input("Ingresa el Numero del Empleado eliminar: ")
        index = buscar_empleado(No_empleado)
        if index != -1:
            lista_empleados.pop(index)
            print("Empleado eliminado correctamente.")
        else:
            print("Empleado no encontrado.")
    
    elif opcion == 5:
        if lista_empleados:
            for empleado in lista_empleados:
                empleado.imprimir_informacion()
                print("-")
        else:
            print("No hay empleados registrados.")
    
    elif opcion == 6:
        print("Saliendo del programa...")
        break

    else:
        print("Opción no válida, intenta de nuevo.")