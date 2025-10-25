class Tarea:
    def __init__(self, titulo, prioridad):
        if titulo == "" or prioridad < 1 or prioridad > 5:
            raise ValueError("Datos inválidos.")
        self.titulo = titulo
        self.prioridad = prioridad
        self.completada = False

    def completar(self):
        self.completada = True

    def mostrar(self):
        estado = "[X]" if self.completada else "[ ]"
        return f"{estado} {self.titulo} (prio {self.prioridad})"


class Proyecto:
    def __init__(self):
        self.tareas = []

    def agregar(self, tarea):
        self.tareas.append(tarea)

    def mostrar(self):
        print("Tareas del proyecto:")
        for t in self.tareas:
            print(t.mostrar())
        print(f"Progreso: {self.progreso():.2f}%")

    def completar_tarea(self, titulo):
        for t in self.tareas:
            if t.titulo.lower() == titulo.lower():
                t.completar()
                print(f"Completar: {t.titulo}")
                return
        print("No se encontró la tarea.")

    def progreso(self):
        if len(self.tareas) == 0:
            return 0
        comp = sum(1 for t in self.tareas if t.completada)
        return (comp / len(self.tareas)) * 100


if __name__ == "__main__":
    p = Proyecto()
    p.agregar(Tarea("Armar programa", 5))
    p.agregar(Tarea("Resolver funciones", 3))
    p.agregar(Tarea("Editar procedimientos", 2))
    p.mostrar()
    print()
    p.completar_tarea("Resolver funciones")
    p.mostrar()
