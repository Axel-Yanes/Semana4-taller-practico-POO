# ==========================================================
# ARCHIVO PRINCIPAL (main.py)
# ----------------------------------------------------------
# Este archivo representa el punto de inicio del programa.
#
# Su función es:
# 1. Importar las clases necesarias.
# 2. Crear objetos Producto y Cliente.
# 3. Crear una instancia de Restaurante.
# 4. Registrar los productos y clientes.
# 5. Mostrar la información almacenada.
#
# Este ejemplo permite observar cómo interactúan varias
# clases dentro de un programa orientado a objetos.
# ==========================================================

# ----------------------------------------------------------
# IMPORTACIÓN DE CLASES
# ----------------------------------------------------------
# Se importan las clases definidas en otros módulos del
# proyecto para poder utilizarlas en este archivo.
# ----------------------------------------------------------
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

# ==========================================================
# CREACIÓN DE OBJETOS PRODUCTO
# ==========================================================
# A partir de la clase Producto se crean varios objetos.
#
# Aunque todos pertenecen a la misma clase, cada objeto
# posee sus propios valores de nombre, categoría y precio.
# ==========================================================
producto1 = Producto(
    "Arroz con pollo al horno",
    "plato",
    4.50
)
producto2 = Producto(
    "Guatita con arroz",
    "plato",
    4.00
)
producto3 = Producto(
    "Seco de gallina criolla",
    "plato",
    5.50
)
producto4 = Producto(
    "Sancocho de carne",
    "plato",
    4.50
)
producto5 = Producto(
    "Menestra de lenteja con arroz",
    "plato",
    3.75
)
producto6 = Producto(
    "Tortillas de maiz con queso",
    "plato",
    2.50
)
producto7 = Producto(
    "Jugo de guanabana",
    "bebida",
    1.50
)
producto8 = Producto(
    "Colada morada",
    "bebida",
    1.25
)
producto9 = Producto(
    "Agua de hierba luisa",
    "bebida",
    1.00
)
producto10 = Producto(
    "Jugo de tomate de arbol",
    "bebida",
    1.50
)

# ==========================================================
# CREACIÓN DE OBJETOS CLIENTE
# ==========================================================
# Se crean objetos de la clase Cliente con información
# específica de cada persona registrada en el restaurante.
# ==========================================================
cliente1 = Cliente(
    "Verónica Suárez",
    1
)
cliente2 = Cliente(
    "Andrés Camacho",
    2
)
cliente3 = Cliente(
    "Lorena Quintero",
    3
)
cliente4 = Cliente(
    "Diego Narváez",
    4
)

# ==========================================================
# ASIGNACIÓN DE PEDIDOS A LOS CLIENTES
# ==========================================================
# Cada cliente selecciona los productos de su preferencia
# mediante el método agregar_pedido().
# ==========================================================
cliente1.agregar_pedido(producto1)   # Arroz con pollo al horno
cliente1.agregar_pedido(producto7)   # Jugo de guanabana

cliente2.agregar_pedido(producto3)   # Seco de gallina criolla
cliente2.agregar_pedido(producto5)   # Menestra de lenteja con arroz
cliente2.agregar_pedido(producto9)   # Agua de hierba luisa

cliente3.agregar_pedido(producto4)   # Sancocho de carne
cliente3.agregar_pedido(producto10)  # Jugo de tomate de arbol

cliente4.agregar_pedido(producto2)   # Guatita con arroz
cliente4.agregar_pedido(producto6)   # Tortillas de maiz con queso
cliente4.agregar_pedido(producto8)   # Colada morada

# ==========================================================
# CREACIÓN DEL RESTAURANTE
# ==========================================================
# Se instancia un objeto Restaurante.
#
# Este objeto actuará como administrador central de los
# productos y clientes registrados en el sistema.
# ==========================================================
restaurante = Restaurante("La Receta Casera")

# ==========================================================
# REGISTRO DE PRODUCTOS EN EL MENÚ
# ==========================================================
# Los productos creados previamente son agregados al menú
# interno del restaurante.
# ==========================================================
restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)
restaurante.agregar_producto(producto3)
restaurante.agregar_producto(producto4)
restaurante.agregar_producto(producto5)
restaurante.agregar_producto(producto6)
restaurante.agregar_producto(producto7)
restaurante.agregar_producto(producto8)
restaurante.agregar_producto(producto9)
restaurante.agregar_producto(producto10)

# ==========================================================
# REGISTRO DE CLIENTES
# ==========================================================
# Se registran los clientes dentro del restaurante
# utilizando el método correspondiente.
# ==========================================================
restaurante.registrar_cliente(cliente1)
restaurante.registrar_cliente(cliente2)
restaurante.registrar_cliente(cliente3)
restaurante.registrar_cliente(cliente4)

# ==========================================================
# VISUALIZACIÓN DE INFORMACIÓN
# ==========================================================
# Finalmente se muestra en pantalla el menú completo y
# todos los clientes con sus pedidos y totales.
#
# Los métodos mostrar_menu() y mostrar_clientes() recorren
# las listas internas e imprimen cada objeto.
# ==========================================================
print("=== RESTAURANTE ===")
print(restaurante)

print("\n=== MENÚ DISPONIBLE ===")
restaurante.mostrar_menu()

print("\n=== CLIENTES Y PEDIDOS ===")
restaurante.mostrar_clientes()