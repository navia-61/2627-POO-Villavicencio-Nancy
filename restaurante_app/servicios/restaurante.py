class Restaurante:
    """Gestiona los productos y clientes registrados en el sistema del restaurante."""  

    def __init__(self, nombre_local: str,direccion:str):
        self. nombre_local = nombre_local
        self. direccion = direccion
        self. menu = []
        self. clientes = []

    def agregar_producto(self, producto):
        """Registra un nuevo producto en el menu del restaurante."""
        self.menu.append(producto)
    
    def registrar_cliente(self, cliente ):
        """Registra un nuevo cliente en la base del restaurante."""
        self.clientes.append(cliente)

    def mostrar_menu(self ) :
        """Imprime de forma organizada todos los productos disponibles."""
        print(f"\n--- MENU DE {self.nombre_local.upper()} ---")
        if not self.menu:
            print("No hay productos registrados.")
        for prod in self .menu:
            print(f"  . {prod}") 

    def mostrar_clientes(self):
        """Imprime de forma organizada los clientes y su consumo."""
        print(f"\n--- CLIENTES REGISTRADOS EN {self.nombre_local.upper()} ---")
        if not self .clientes:
            print("No hay clientes registrados.")
        for cli in self.clientes:
            print(f" . {cli}")   

    def __str__(self) -> str:
        return (
            f"Restaurante '{self .nombre_local}' ({self .direccion}) | "
            f"Platos en menu: {len(self .menu)} | Clientes:  {len(self.clientes)}"
        )              




    




