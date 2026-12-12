# Tarea Semana 3: Comparación entre Programación Tradicional y Programación Orientada a Objetos

**Estudiante:** Girón Mera Richard Jackson  
**Asignatura:** Programación Orientada a Objetos — Universidad Estatal Amazónica (UEA)

## Descripción de los programas desarrollados

Este repositorio contiene dos soluciones en Python para gestionar la información básica de mascotas (nombre, especie y edad):

1. **Programación Tradicional (`programacion_tradicional/tradicional.py`):**  
   Resuelve el problema mediante funciones independientes (`registrar_mascota`, `mostrar_mascota` y `main`) y variables sueltas, solicitando los datos por teclado sin utilizar clases ni objetos.

2. **Programación Orientada a Objetos (`programacion_poo/mascota.py` y `programacion_poo/main.py`):**  
   Modela el problema mediante la clase `Mascota` (con los atributos `nombre`, `especie` y `edad`, y los métodos `mostrar_informacion()` y `hacer_sonido()`), separando la definición de la clase en `mascota.py` y la creación y uso de los objetos en `main.py`.

## Reflexión sobre las diferencias encontradas

- **Organización del código:** En la programación tradicional, los datos (variables) y las acciones (funciones) están separados, por lo que hay que pasar los valores manualmente entre funciones. En la POO, los datos y los comportamientos quedan agrupados dentro de una misma unidad (`Mascota`), lo que hace el código más ordenado y modular.
- **Reutilización y escalabilidad:** Con el enfoque tradicional, manejar muchas mascotas requeriría múltiples variables o listas paralelas. Con la POO, basta con instanciar nuevos objetos a partir de la misma clase sin duplicar lógica.
- **Mantenimiento:** Separar la clase (`mascota.py`) del programa principal (`main.py`) facilita modificar o ampliar las funciones de una mascota en un solo lugar sin afectar el resto del sistema.

## Ejecución

```bash
python programacion_tradicional/tradicional.py
python programacion_poo/main.py
```