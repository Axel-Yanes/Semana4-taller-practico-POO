# ==========================================================
# CLASE: Cliente
# ----------------------------------------------------------
# Esta clase representa a un cliente dentro de un sistema
# de gestión de restaurante.
#
# Cada objeto creado a partir de esta clase almacenará la
# información básica de una persona que realiza un pedido
# dentro del restaurante.
#
# Atributos:
# - nombre       : Nombre completo del cliente.
# - numero_mesa  : Número de mesa asignada al cliente.
# - pedidos      : Lista de productos solicitados.
#
# Ejemplo de creación:
#
# cliente1 = Cliente(
#     "Verónica Suárez",
#     1
# )
# ==========================================================
class Cliente:
    def __init__(self, nombre, numero_mesa):
        """
        Constructor de la clase Cliente.
        Este método se ejecuta automáticamente cuando se crea
        un nuevo objeto Cliente.

        Parámetros:
            nombre      (str): Nombre del cliente.
            numero_mesa (int): Número de mesa asignada.

        Los datos recibidos se almacenan como atributos de
        instancia para que cada objeto tenga su propia
        información.
        """
        # Almacena el nombre del cliente.
        self.nombre = nombre
        # Almacena el número de mesa asignada.
        self.numero_mesa = numero_mesa
        # Lista vacía donde se guardarán los productos pedidos.
        self.pedidos = []

    def agregar_pedido(self, producto):
        """
        Agrega un producto a la lista de pedidos del cliente.

        Parámetros:
            producto (Producto): Objeto de tipo Producto que
                                 el cliente ha solicitado.

        Funcionamiento:
            Utiliza el método append() para insertar el
            producto al final de la lista de pedidos.
        """
        self.pedidos.append(producto)

    def calcular_total(self):
        """
        Calcula el total a pagar sumando el precio de todos
        los productos en la lista de pedidos.

        Retorna:
            float: Suma total de los precios de los pedidos.
        """
        total = 0
        for producto in self.pedidos:
            total += producto.precio
        return total

    def mostrar_informacion(self):
        """
        Devuelve una cadena de texto con la información
        principal del cliente.

        Retorna:
            str: Nombre del cliente y número de mesa.

        Ejemplo de salida:
            Verónica Suárez (Mesa N°1)
        """
        return f"{self.nombre} (Mesa N°{self.numero_mesa})"

    def __str__(self):
        """
        Método especial utilizado por Python para definir
        cómo se mostrará el objeto cuando se imprima con
        la función print().

        Retorna:
            str: Nombre del cliente.

        Ejemplo:
            print(cliente1)
        Salida:
            Verónica Suárez
        """
        return self.nombre