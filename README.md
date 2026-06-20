# Restaurante App - Programación Orientada a Objetos en Python

## Autor

Axel Dilan Yanes Urbano 

---

## Descripción del Sistema

Restaurante App es una aplicación desarrollada en Python utilizando el paradigma
de Programación Orientada a Objetos (POO). El sistema permite registrar productos
del menú y clientes del restaurante "La Receta Casera", asignar pedidos a cada
cliente y calcular el total a pagar.

---

## Estructura del Proyecto
```
restaurante_app/

├── modelos/
│   ├── producto.py
│   └── cliente.py
├── servicios/
│   └── restaurante.py
└── main.py
```

| Carpeta   | Función                                                        |
|-----------|----------------------------------------------------------------|
| modelos   | Contiene las clases que representan las entidades del sistema. |
| servicios | Contiene la lógica de gestión y administración de objetos.     |
| main.py   | Punto de entrada de la aplicación.                             |

---


## Reflexión

Separar el código en módulos hace que el proyecto sea más fácil de entender
y de corregir cuando algo falla. En lugar de tener todo en un solo archivo,
cada parte cumple su propia función, lo que ayuda a mantener el código
ordenado y claro.