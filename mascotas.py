"""
Sistema de gestión de mascotas para una veterinaria.

Modela mascotas con edad, especie y estado de vacunación,
y una veterinaria que puede registrar, listar y buscar mascotas
para actualizar su información.
"""


class Mascota:
    def __init__(self, nombre, edad, especie, vacunado=False):
        self.nombre = nombre
        self.edad = edad
        self.especie = especie
        self.vacunado = vacunado

    def envejecer(self):
        if self.edad > 0:
            self.edad += 1
            print(f"Tu mascota {self.nombre} ahora tiene {self.edad} años")
        else:
            print("Edad inválida")

    def vacunar(self):
        if not self.vacunado:
            self.vacunado = True
            print(f"Ahora {self.nombre} está vacunado")
        else:
            print("Tu mascota ya está vacunada")

    def es_joven(self):
        return self.edad < 3

    def __str__(self):
        vacunado_str = "vacunado" if self.vacunado else "no vacunado"
        estado = "joven" if self.es_joven() else "adulto"
        return f"{self.nombre} ({self.especie}) - {self.edad} años, {vacunado_str}, {estado}"


class Veterinaria:
    def __init__(self):
        self.mascotas = []

    def agregar_mascota(self, mascota):
        self.mascotas.append(mascota)
        print(f"{mascota.nombre} ha sido agregada con éxito")

    def mostrar_mascotas(self):
        if not self.mascotas:
            print("No hay mascotas registradas")
        else:
            print("Lista de mascotas registradas:")
            for mascota in self.mascotas:
                print(mascota)

    def buscar_mascotas(self, nombre):
        for mascota in self.mascotas:
            if mascota.nombre.lower() == nombre.lower():
                return mascota
        return None


if __name__ == "__main__":
    vet = Veterinaria()
    mascota1 = Mascota("Tom", 2, "gato", False)
    mascota2 = Mascota("Firu", 2, "perro", True)
    mascota3 = Mascota("Salomon", 5, "gato", False)

    vet.agregar_mascota(mascota1)
    vet.agregar_mascota(mascota2)
    vet.agregar_mascota(mascota3)
    vet.mostrar_mascotas()

    nombre = input("¿Qué mascota deseas vacunar? ")
    mascota_encontrada = vet.buscar_mascotas(nombre)
    if mascota_encontrada:
        mascota_encontrada.vacunar()
    else:
        print("Mascota no encontrada")
