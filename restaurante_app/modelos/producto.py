# ==========================================================
# CLASE: Producto
# ----------------------------------------------------------
# Esta clase representa un producto disponible dentro de un
# sistema de gestión de restaurante.
#
# Cada objeto creado a partir de esta clase almacenará la
# información correspondiente a un plato o bebida específica.
#
# Atributos:
# - nombre    : Nombre del producto.
# - categoria : Tipo de producto ("plato" o "bebida").
# - precio    : Precio en dólares del producto.
#
# Ejemplo de creación:
#
# producto1 = Producto(
#     "Arroz con pollo al horno",
#     "plato",
#     4.50
# )
# ==========================================================
class Producto:
    def __init__(self, nombre, categoria, precio):
        """
        Constructor de la clase Producto.
        Este método se ejecuta automáticamente cuando se crea
        un nuevo objeto Producto.

        Parámetros:
            nombre    (str)  : Nombre del plato o bebida.
            categoria (str)  : Categoría del producto.
            precio    (float): Precio en dólares.

        Los valores recibidos se almacenan dentro del objeto
        utilizando atributos de instancia.
        """
        # Almacena el nombre del producto.
        self.nombre = nombre
        # Almacena la categoría del producto.
        self.categoria = categoria
        # Almacena el precio del producto.
        self.precio = precio

    def mostrar_informacion(self):
        """
        Devuelve una cadena de texto con la información
        principal del producto.

        Retorna:
            str: Texto con el nombre, categoría y precio.

        Ejemplo de salida:
            Arroz con pollo al horno | Categoría: plato | Precio: $4.50
        """
        return f"{self.nombre} | Categoría: {self.categoria} | Precio: ${self.precio:.2f}"

    def __str__(self):
        """
        Método especial utilizado por Python para definir
        cómo se mostrará el objeto cuando se imprima con
        la función print().

        Retorna:
            str: Representación amigable del producto.

        Ejemplo:
            print(producto1)
        Salida:
            Arroz con pollo al horno - $4.50
        """
        return f"{self.nombre} - ${self.precio:.2f}"