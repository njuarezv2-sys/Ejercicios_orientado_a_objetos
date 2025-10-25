class Contacto:
    def __init__(self, nombre, tel, correo):
        if nombre == "" or not tel.isdigit() or "@" not in correo:
            raise ValueError("Datos incorrectos estimado.")
        self.nombre = nombre
        self.tel = tel
        self.correo = correo


class Agenda:
    def __init__(self):
        self.contactos = []

    def agregar(self, c):
        for cont in self.contactos:
            if cont.nombre.lower() == c.nombre.lower():
                print("Ese contacto ya existe :)")
                return
        self.contactos.append(c)
        print(f"Contacto agregado: {c.nombre}")

    def buscar(self, nombre):
        for c in self.contactos:
            if c.nombre.lower() == nombre.lower():
                print(f"Nombre: {c.nombre} | Tel: {c.tel} | Email: {c.correo}")
                return
        print("No encontrado.")

    def actualizar(self, nombre, nuevo_tel):
        for c in self.contactos:
            if c.nombre.lower() == nombre.lower():
                c.tel = nuevo_tel
                print(f"Actualizar '{nombre}' → Teléfono cambiado.")
                return
        print("No se encontró el contacto.")

    def eliminar(self, nombre):
        for c in self.contactos:
            if c.nombre.lower() == nombre.lower():
                self.contactos.remove(c)
                print(f"Eliminar '{nombre}' → Hecho.")
                return
        print("No encontrado.")

    def mostrar_por_letra(self, letra):
        lista = [c.nombre for c in self.contactos if c.nombre.startswith(letra)]
        if len(lista) == 0:
            print("No hay contactos con esa letra.")
        else:
            for i, n in enumerate(lista, 1):
                print(f"{i}) {n}")


if __name__ == "__main__":
    a = Agenda()
    a.agregar(Contacto("Marlon del aguila", "178512", "marlon@mail.com"))
    a.agregar(Contacto("Raul Yup ", "43025487", "raul@mail.com"))
    a.agregar(Contacto("Neri Juarez", "9914706", "neri@mail.com"))

    print()
    a.buscar("Raul")
    a.actualizar("Neri Juarez", "11862022")

    print("\nContactos con 'R':")
    a.mostrar_por_letra("R")

    a.eliminar("Marlon del aguila")
