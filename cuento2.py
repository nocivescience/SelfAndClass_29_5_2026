class Persona:
    def __init__(self, nombre, apellido, edad):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
    
    def __str__(self):
        return f"Tu nombre es: {self.nombre} y tu apellido es {self.apellido} y tu edad es cerca de {self.edad}"
    def calculo_salario(self, salario):
        return f"Te puedo pagar lo siguiente: ${salario}"
    
class Programador(Persona):
    def __init__(self,nombre, apellido, edad, bono):
        self.bono= bono
        super().__init__(nombre, apellido, edad)
    def __str__(self):
        return super().__str__() + f" | tu bono podría ser: ${self.bono}"
    def calculo_salario(self, salario):
        return super().calculo_salario(self.bono)
    
if __name__ == "__main__":
    print("------Registro de Personal--------")
    emp1 = Persona('Ricardo', "Fuentes", 52)
    print(emp1)
    prog1= Programador("Farnaz", "Norambuena", 54, 8000)
    print(prog1)