# Sistema de Gestión de Restaurante

Aplicación en Python para gestionar clientes y productos de un restaurante mediante un menú interactivo en consola.

## Descripción general

Este proyecto permite registrar, listar y buscar:

- Productos del restaurante
- Clientes registrados

La aplicación está organizada por capas para mantener una estructura clara y fácil de extender:

- `modelos/`: define las entidades del negocio
- `servicios/`: contiene la lógica de gestión
- `main.py`: punto de entrada de la aplicación

## Características

- Registro de productos con nombre, categoría, precio y disponibilidad
- Registro de clientes con nombre, correo e identificador
- Listado completo de productos y clientes
- Búsqueda por nombre o identificador
- Menú interactivo de consola para usar la aplicación


## Estructura del proyecto

```text
restaurante_app/
├── main.py
├── modelos/
│   ├── __init__.py
│   ├── cliente.py
│   └── producto.py
└── servicios/
    ├── __init__.py
    └── restaurante.py
```

## Descripción de archivos

### `main.py`

Archivo principal de la aplicación. Aquí se presenta el menú de opciones, se capturan entradas del usuario y se invoca la lógica de servicio para administrar clientes y productos.

### `modelos/cliente.py`

Define la clase `Cliente`, la cual almacena los datos básicos de un cliente:

- nombre
- correo
- identificador

### `modelos/producto.py`

Define la clase `Producto`, con validaciones para:

- nombre
- categoría
- precio
- disponibilidad

### `servicios/restaurante.py`

Contiene la clase `Restaurante`, responsable de:

- registrar productos
- listar productos
- buscar productos
- registrar clientes
- listar clientes
- buscar clientes


## Flujo de uso

Al iniciar la aplicación, se pedirá:

1. El nombre del restaurante
2. La opción del menú que deseas ejecutar

Opciones disponibles:

- `1`: Registrar producto
- `2`: Listar productos
- `3`: Buscar producto
- `5`: Registrar cliente
- `6`: Listar clientes
- `7`: Buscar cliente
- `0`: Salir


## Objetivo del proyecto

Este proyecto sirve como ejemplo de aplicación pequeña en Python con enfoque en programación orientada a objetos (POO), organización por paquetes y separación entre modelos y servicios.
