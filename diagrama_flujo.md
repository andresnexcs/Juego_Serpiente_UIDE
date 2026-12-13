
```mermaid
flowchart TD
    A([Inicio]) --> B[Inicializar ventana y variables]
    B --> C[Crear serpiente y comida]
    C --> D[Mover serpiente]
    D --> E{¿Colisión?}
    E -- Sí --> F[Guardar récord]
    F --> G[Mostrar GAME OVER]
    G --> H{¿Reiniciar?}
    H -- Sí --> C
    H -- No --> I([Fin])
    E -- No --> J{¿Comió?}
    J -- Sí --> K[Aumentar tamaño y puntos]
    K --> L[Generar nueva comida]
    L --> D
    J -- No --> D
```
