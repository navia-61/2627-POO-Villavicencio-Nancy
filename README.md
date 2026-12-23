Sistema de Gestion de Restaurante ('restaurante_app')

Estudiante: Nancy Jacqueline Villavicencio Alvarez
Asignatura:Programación Orientada a Objetos (semana4) 

---

1. Descripcion del sistema
Este proyecto consiste en una aplicacion basica desarrollada en python bajo el paradigma de Programacion Orientada o objetos (POO0) para gestionar las operaciones principales del restaurante "Las delicias de mi tierra". El sistema permite registrar platos y bebidas en el menu, actualizar sus precios, registrar clientes, asociar pedidos a cada cliente, calcular su consumo total y mostrar toda la informacion de manera organizada en consola.

---

2. Estructura del proyecto
El proyecto esta organizado de forma modular separando responsabilidadesentre modelos, servicios y el punto de ejecucion:

restaurante_app/
|___ modelos
|    |__producto.py        Define la clase de Producto (codigo, nombre, categoria y precio).
|    |__cliente.py         Define la clase de Cliente (cedula, nombre, telefono y lista de pedidos).
|___ servicios/
|  |____restaurante.py      Define la clase Restaurante que administra el menu y los clientes.
|____main.py                Archivo principal donde se instancian los objetos y se ejecuta el sistema.

---

3. Reflexion sobre la modularizacion del software
Modularizar un proyecto y separar responsabilidades (dividiendo los datos en 'modelos', la logica del negocio en 'servicios'y la ejecucion en 'main.py') es fundamental en el desarrollo de software porque hace que el codigo sea mas limpio, ordenado y facil de entender. Ademas, permite corregir errores o agregar nuevas funciones en un archivo especifico sin afectar el resto del programa, facilitando el mantenikientomy la reutilizacion de las clase en futuros proyectos.
