from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

def main():
    mi_restaurante = Restaurante("Las delicias de mi tierra", "Av. Principal 125")
    print("Sistema inicializado:") 
    print(mi_restaurante)

    prod1 = Producto("PO1", "Encebollado Mixto", "Plato fuerte", 4.50)
    prod2 = Producto("PO2", "Ceviche de cammaron", "Entrada", 6.00)
    prod3 = Producto("PO3", "Jugo de Naranja Natural", "Bebida", 1.50)

    mi_restaurante.agregar_producto(prod1)
    mi_restaurante.agregar_producto(prod2)
    mi_restaurante.agregar_producto(prod3)

    cliente1 = Cliente("0912345678", "Carlos Mendoza", "0991112233")
    cliente2 = Cliente("0987654321", "Ana Lucia Torres", "0984445566")

    mi_restaurante.registrar_cliente(cliente1)
    mi_restaurante.registrar_cliente(cliente2)

    cliente1.registrar_pedido(prod1)
    cliente1.registrar_pedido(prod2)
    cliente1.registrar_pedido(prod3)

    prod3.actualizar_precio(1.75)

    mi_restaurante.mostrar_menu()
    mi_restaurante.mostrar_clientes()

if __name__ == "__main__":
    main()     




