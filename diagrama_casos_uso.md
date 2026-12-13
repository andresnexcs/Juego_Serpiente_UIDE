
```mermaid
flowchart LR
    J([Jugador])

    subgraph S["Sistema: Juego de la Serpiente"]
        A([Iniciar partida])
        B([Controlar dirección])
        C([Pausar partida])
        D([Reanudar partida])
        E([Consultar puntuación])
        F([Reiniciar partida])
        G([Mover serpiente])
        H([Generar comida])
        I([Detectar colisiones])
        K([Actualizar puntuación])
        L([Guardar récord])
    end

    J --- A
    J --- B
    J --- C
    J --- D
    J --- E
    J --- F

    A --> G
    G --> H
    G --> I
    H --> K
    I --> L
    K --> E
```
