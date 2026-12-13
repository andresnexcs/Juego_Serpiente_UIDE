
```mermaid
flowchart TD
    A["CAPA DE PRESENTACIÓN<br/>Ventana Tkinter<br/>Tablero y marcador<br/>Botones y controles"]
    B["CAPA DE LÓGICA DEL JUEGO<br/>Movimiento de serpiente<br/>Generación de comida<br/>Colisiones y puntuación"]
    C["CAPA DE DATOS<br/>Archivo record.txt<br/>Lectura y escritura del récord"]

    A --> B
    B --> C
    C --> B
    B --> A
```
