# Simulador del Acertijo del Granjero, el Lobo, la Gallina y el Maíz en Python

Implementación orientada a objetos en Python que modela y simula el clásico problema de cruce de río (granjero, lobo, gallina y maíz), validando la legalidad de cada movimiento, comprobando restricciones de convivencia sin supervisión y ejecutando una secuencia de solución paso a paso.

## Tecnologías
- Python 3 (programación orientada a objetos)

## Estructura del proyecto
```text
├── Reglas.py
├── Juego.py
└── README.md
```
## Funcionamiento
Juego.py: Instancia JuegoGallina, recorre plan_experto (una secuencia de 7 movimientos), verifica cada paso con mover y verificar_reglas, imprime el estado tras cada jugada válida y reporta si se completa el cruce sin infringir reglas.
Reglas.py:
- Inicializa los elementos (granjero, lobo, gallina, maiz) en orilla_izquierda y deja orilla_derecha vacía.
- mover(item, direccion): Valida que el granjero se encuentre en la orilla correspondiente (ida desde origen o vuelta desde destino), que el elemento a transportar esté en esa misma orilla (o que el cruce sea "solo") y actualiza ambos conjuntos.
- verificar_reglas(): Detecta si quedan lobo y gallina juntos sin el granjero, o gallina y maíz juntos sin el granjero, en cualquiera de las dos orillas.
- mostrar_estado(paso): Imprime el número de paso y el contenido ordenado de ambas orillas.  

## Ejecución
- Clona o descarga Juego.py y Reglas.py en el mismo directorio.
- Ejecuta juego.py

## Autor 
Angel Kenneth Sánchez Sandoval
