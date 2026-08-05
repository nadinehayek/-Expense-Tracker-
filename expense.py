class Expense:

    def __init__(self, categoria, cantidad, fecha, descripcion):

        self.categoria = categoria

        try:

            self.cantidad = float(cantidad)

        except ValueError:

            raise ValueError(
                "La cantidad debe ser un número"
            )

        if self.cantidad < 0:

            raise ValueError(
                "La cantidad no puede ser negativa"
            )

        self.fecha = fecha
        self.descripcion = descripcion


    def __str__(self):

        return (
            f"Categoria: {self.categoria} | "
            f"Cantidad: ${self.cantidad:.2f} | "
            f"Fecha: {self.fecha} | "
            f"Descripcion: {self.descripcion}"
        )
