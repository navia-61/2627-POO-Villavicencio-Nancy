class Cliente:
    """Representa a una persona que realiza o consume un pedido en el restaurante."""

    def __init__(self, cedula: str, nombre: str, telefono: str):
        self. cedula = cedula
        self. nombre = nombre
        self. telefono = telefono
        self. pedidos = []

    def registrar_pedido(self, producto):
        """Agrega un objeto Producto al historial de consumo del cliente."""
        self. pedidos.append(producto)

    def calcular_total_consumo(self) -> float:
        """Calcula el monto total de todos los productos pedidos por el cliente."""
        return sum(item.precio for item in self.pedidos)
    def __str__(self) -> str:
        total = self.calcular_total_consumo()
        return (
            f"Cliente: {self.nombre} (ID: {self.cedula}) | "
            f"Tel: {self.telefono} | Productos pedidos: {len(self.pedidos)} | "
            f"Total consumido: ${total:.2f}"
        )



        

