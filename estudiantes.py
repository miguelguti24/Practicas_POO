"""
Sistema de gestión de notas de estudiantes.

Modela un curso con estudiantes, cada uno con su lista de notas,
y calcula promedios individuales y generales, además de
clasificar quiénes aprobaron o reprobaron.
"""


class Estudiante:
    def __init__(self, nombre, idestudiante):
        self.nombre = nombre
        self.idestudiante = idestudiante
        self.notas = []

    def agregar_nota(self, nota):
        if 0 <= nota <= 5:
            self.notas.append(nota)
        else:
            print("Las notas van de 0 a 5")

    def promedio(self):
        if len(self.notas) == 0:
            return 0
        return sum(self.notas) / len(self.notas)

    def estado(self):
        if self.promedio() >= 3:
            return "aprobado"
        else:
            return "reprobado"

    def __str__(self):
        return f"Estudiante {self.nombre} - {self.idestudiante} Resultado: {self.estado()}"


class Curso:
    def __init__(self, nombre_curso):
        self.nombre_curso = nombre_curso
        self.estudiantes = []

    def agregar_estudiante(self, estudiante):
        self.estudiantes.append(estudiante)

    def mostrar_estudiante(self):
        if not self.estudiantes:
            print("No hay estudiantes registrados en el curso.")
        else:
            print(f"Estudiantes del curso {self.nombre_curso}:")
            for estudiante in self.estudiantes:
                print(estudiante)

    def promedio_general(self):
        if not self.estudiantes:
            return 0
        total = sum(est.promedio() for est in self.estudiantes)
        return total / len(self.estudiantes)

    def aprobados(self):
        return [est for est in self.estudiantes if est.estado() == "aprobado"]

    def reprobados(self):
        return [est for est in self.estudiantes if est.estado() == "reprobado"]


if __name__ == "__main__":
    curso1 = Curso("Matemáticas")

    estudiante1 = Estudiante("Sara", "1234")
    estudiante1.agregar_nota(2.9)
    estudiante1.agregar_nota(4.5)

    estudiante2 = Estudiante("Jose", 234)
    estudiante2.agregar_nota(3.2)
    estudiante2.agregar_nota(1.0)

    estudiante3 = Estudiante("Andres", 264)
    estudiante3.agregar_nota(4.2)
    estudiante3.agregar_nota(2.0)

    curso1.agregar_estudiante(estudiante1)
    curso1.agregar_estudiante(estudiante2)
    curso1.agregar_estudiante(estudiante3)

    curso1.mostrar_estudiante()
    print(f"Promedio general: {curso1.promedio_general():.2f}")
    print("Aprobados:", [e.nombre for e in curso1.aprobados()])
    print("Reprobados:", [e.nombre for e in curso1.reprobados()])
