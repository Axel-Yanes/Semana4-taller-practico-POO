# ==========================================================
# CLASE: Restaurante
# ----------------------------------------------------------
# Esta clase representa un restaurante encargado de
# administrar productos del menú y clientes registrados.
#
# Su función principal es almacenar, organizar y mostrar
# la información de los productos y clientes del sistema.
#
# El restaurante utiliza listas para guardar múltiples
# objetos creados a partir de las clases Producto y Cliente.
#
# Atributos:
# - nombre    : Nombre del restaurante.
# - productos : Lista que almacena los objetos Producto.
# - clientes  : Lista que almacena los objetos Cliente.
#
# Ejemplo de creación:
#
# restaurante = Restaurante("La Receta Casera")
# ==========================================================

# Importación de las clases definidas en la carpeta modelos.
from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    def __init__(self, nombre):
        """
        Constructor de la clase Restaurante.
        Este método se ejecuta automáticamente al crear un
        nuevo objeto Restaurante.

        Parámetros:
            nombre (str): Nombre del restaurante.

        Inicializa dos listas vacías que permitirán almacenar
        productos y clientes durante la ejecución del programa.
        """
        # Almacena el nombre del restaurante.
        self.nombre = nombre
        # Lista donde se almacenarán los objetos Producto.
        self.productos = []
        # Lista donde se almacenarán los objetos Cliente.
        self.clientes = []

    def agregar_producto(self, producto):
        """
        Agrega un producto al menú del restaurante.

        Parámetros:
            producto (Producto): Objeto de tipo Producto que
                                 será registrado en el menú.

        Funcionamiento:
            Utiliza el método append() para insertar el
            objeto al final de la lista de productos.
        """
        self.productos.append(producto)

    def registrar_cliente(self, cliente):
        """
        Registra un nuevo cliente en el restaurante.

        Parámetros:
            cliente (Cliente): Objeto de tipo Cliente que
                               será agregado al sistema.

        Funcionamiento:
            Utiliza el método append() para almacenar el
            cliente en la lista correspondiente.
        """
        self.clientes.append(cliente)

    def mostrar_menu(self):
        """
        Muestra todos los productos registrados en el menú
        del restaurante.

        Funcionamiento:
            Recorre la lista de productos utilizando un ciclo
            for y muestra cada objeto mediante print().

        Nota:
            Cuando se imprime un objeto Producto, Python ejecuta
            automáticamente el método especial __str__()
            definido en dicha clase.
        """
        for producto in self.productos:
            print(producto)

    def mostrar_clientes(self):
        """
        Muestra todos los clientes registrados en el restaurante
        junto con sus pedidos y total a pagar.

        Funcionamiento:
            Recorre la lista de clientes utilizando un ciclo
            for y muestra la información de cada uno.
        """
        for cliente in self.clientes:
            print(cliente.mostrar_informacion())
            if cliente.pedidos:
                for producto in cliente.pedidos:
                    print(f"  + {producto.mostrar_informacion()}")
                print(f"  Total a pagar: ${cliente.calcular_total():.2f}")
            else:
                print("  Sin pedidos registrados.")

    def __str__(self):
        """
        Método especial utilizado por Python para definir
        cómo se mostrará el objeto cuando se imprima con
        la función print().

        Retorna:
            str: Nombre del restaurante.

        Ejemplo:
            print(restaurante)
        Salida:
            La Receta Casera
        """
        return self.nombre