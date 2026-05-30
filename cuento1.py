class Empleado:
    def __init__(self, nombre, salario_base):
        self.nombre = nombre
        self.salario_base= salario_base
    def __str__(self):
        return f"Empleado: {self.nombre} | y con salario base: {self.salario_base}"
    def calcular_pago(self):
        return self.salario_base

class Gerente(Empleado):
    def __init__(self, nombre, salario_base, bono):
        self.bono= bono
        super().__init__(nombre, salario_base)
    def __str__(self):
        return super().__str__() + f" | Bono:${self.bono}"
    def calcular_pago(self):
        return super().calcular_pago() + self.bono
    
if __name__== "__main__":
    print("------ Registro de Personal -------")
    emp1 = Empleado("Carlitos", 1000)
    print(emp1)
    print(f"Pago Total de {emp1.nombre}: ${emp1.calcular_pago()}\n")
    gerente1 = Gerente("Ania", 2000, 600)
    print(gerente1)
    print(f"Pago Total de (gerente1.nombre): ${gerente1.calcular_pago()}")