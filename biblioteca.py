class Libro:
    def __init__(self, titulo, autor, anio):
        if titulo == "" or autor == "" or anio <= 0:
            raise ValueError("Datos incorrectos no valido.")
        self.titulo = titulo
        self.autor = autor
        self.anio = anio

    def mostrar(self):
        return f"{self.titulo} - {self.autor} ({self.anio})"


class Biblioteca:
    def __init__(self):
        self.libros = []

    def agregar(self, libro):
        self.libros.append(libro)

    def listar(self):
        for i, l in enumerate(self.libros, 1):
            print(f"{i}) {l.mostrar()}")

    def buscar(self, titulo):
        encontrados = [l for l in self.libros if titulo.lower() in l.titulo.lower()]
        if len(encontrados) == 0:
            print("No se encontraron libros.")
        else:
            for i, l in enumerate(encontrados, 1):
                print(f"{i}) {l.mostrar()}")

    def eliminar(self, titulo):
        for l in self.libros:
            if l.titulo.lower() == titulo.lower():
                self.libros.remove(l)
                print(f"Eliminado: {l.titulo}")
                return
        print("No se encontró el libro.")


if __name__ == "__main__":
    b = Biblioteca()
    b.agregar(Libro("Titanes en la tierra", "Eren gaejer", 2009))
    b.agregar(Libro("Ninja asesino", "Itachi Uchija", 2012))
    b.agregar(Libro("Death note", "señor L", 2000))
    print("Agregados 3 libros.\n")

    print("Resultados de 'Titanes en la tierra':")
    b.buscar("Titanes en la tierra")

    print("\nBiblioteca completa:")
    b.listar()

    b.eliminar("Ninja asesino")
    print("Biblioteca:")
    b.listar()
