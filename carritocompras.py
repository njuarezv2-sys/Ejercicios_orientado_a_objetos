class Producto:
    def __init__(self, nombre, precio):
        if nombre == "" or precio <= 0:
            raise ValueError("Datos inválidos.")
        self.nombre = nombre
        self.precio = precio


class Carrito:
    def __init__(self):
        self.items = {}

    def agregar(self, prod, cant):
        if cant <= 0:
            print("Cantidad no valida.")
            return
        if prod.nombre in self.items:
            self.items[prod.nombre]["cant"] += cant
            print(f"Agregado: {prod.nombre} x{cant} (acumulado)")
        else:
            self.items[prod.nombre] = {"obj": prod, "cant": cant}
            print(f"Agregado: {prod.nombre} x{cant}")

    def eliminar(self, nombre):
        if nombre in self.items:
            del self.items[nombre]
            print(f"Eliminar '{nombre}' → Hecho.")
        else:
            print("No existe ese producto.")

    def mostrar(self):
        total = 0
        print("\nCarrito:")
        for d in self.items.values():
            sub = d["obj"].precio * d["cant"]
            total += sub
            print(f"- {d['obj'].nombre} x{d['cant']} = Q {sub:.2f}")
        print(f"TOTAL = Q {total:.2f}")


if __name__ == "__main__":
    c = Carrito()
    mandarinas = Producto("Mandarinas", 15)
    lechuga = Producto("Lechuga", 8)

    c.agregar(mandarinas, 6)
    c.agregar(lechuga, 2)
    c.agregar(mandarinas, 3)

    c.mostrar()
    c.eliminar("Lechuga")
    c.mostrar()
