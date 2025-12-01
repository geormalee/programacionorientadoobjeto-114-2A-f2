class Curso:
    def __init__(self, nombre):
        self.nombre = nombre
        self.alumnos = []

    def inscribir_alumno(self, nombre_alumno):
        self.alumnos.append(nombre_alumno)
        print(f"Alumno '{nombre_alumno}' inscrito en el curso '{self.nombre}'.")

    def remover_alumno(self, nombre_alumno):
        if nombre_alumno in self.alumnos:
            self.alumnos.remove(nombre_alumno)
            print(f"Alumno '{nombre_alumno}' removido del curso.")
        else:
            print(f"El alumno '{nombre_alumno}' no está inscrito en el curso.")

    def listar_alumnos(self):
        print(f" Alumnos inscritos en '{self.nombre}':")
        for alumno in self.alumnos:
            print(f"- {alumno}")

    def estado_curso(self):
        print(f"Curso: {self.nombre}")
        self.listar_alumnos()

# Crear un curso
curso_python = Curso("Programación en Python")

# Inscribir alumnos
curso_python.inscribir_alumno("Ana")
curso_python.inscribir_alumno("Luis")
curso_python.inscribir_alumno("Carlos")

# Listar alumnos
curso_python.listar_alumnos()

# Remover un alumno
curso_python.remover_alumno("Luis")

# Intentar remover un alumno no inscrito
curso_python.remover_alumno("Pedro")

# Consultar estado del curso
curso_python.estado_curso()