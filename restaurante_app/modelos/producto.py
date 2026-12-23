class Producto:
    """Representa un plato, bebida o producto disponible en el restaurante."""

    def __init__(self, codigo: str, nombre: str, categoria: str, precio: float):
        self.codigo = codigo
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio

    def actualizar_precio(self, nuevo_precio: float):   
        """Permite modificar el precio del producto si el valor es valido,"""
        if nuevo_precio > 0:
            self.precio = nuevo_precio

    def __str__(self) -> str:
        return f"[{self.codigo}] {self.nombre} ({self.categoria}) - ${self. precio:.2f}"