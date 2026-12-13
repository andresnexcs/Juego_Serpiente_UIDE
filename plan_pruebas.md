
# PLAN DE PRUEBAS
## Proyecto: Juego de la Serpiente

### 1. Objetivo

Comprobar el funcionamiento de las características principales
del videojuego desarrollado en Python mediante pruebas manuales.

### 2. Entorno de pruebas

- Sistema operativo: Windows.
- Lenguaje: Python.
- Entorno de desarrollo: Visual Studio Code.
- Biblioteca gráfica: Tkinter.

### 3. Casos de prueba

| Código | Prueba | Resultado esperado |
|---|---|---|
| CP-01 | Ejecutar main.py | Se abre la ventana del juego |
| CP-02 | Usar las flechas | La serpiente cambia de dirección |
| CP-03 | Comer un alimento | La serpiente crece y suma puntos |
| CP-04 | Pausar la partida | El movimiento se detiene |
| CP-05 | Continuar la partida | El movimiento se reanuda |
| CP-06 | Reiniciar | La partida comienza desde cero |
| CP-07 | Chocar contra una pared | Aparece GAME OVER |
| CP-08 | Chocar contra el cuerpo | Aparece GAME OVER |
| CP-09 | Cerrar y abrir el juego | Se conserva el récord |
| CP-10 | Completar el tablero | Aparece el mensaje de victoria |

### 4. Registro de resultados

Las pruebas deben ejecutarse manualmente y registrarse
con el resultado observado.

Estados posibles:
- Aprobada: el resultado coincide con lo esperado.
- Fallida: el resultado no coincide.
- Pendiente: todavía no se ha comprobado.

### 5. Conclusión

El plan de pruebas permite verificar las funcionalidades
del videojuego y detectar posibles errores antes de su entrega.

## 6. Resultados de las pruebas

| Código | Resultado observado | Estado |
|---|---|---|
| CP-01 | La ventana del juego se abre correctamente. | Aprobada |
| CP-02 | La serpiente responde a las flechas. | Aprobada |
| CP-03 | La serpiente crece y suma puntos al comer. | Aprobada |
| CP-04 | El juego se detiene al pausar. | Aprobada |
| CP-05 | El juego continúa después de la pausa. | Aprobada |
| CP-06 | La partida se reinicia correctamente. | Aprobada |
| CP-07 | Se detecta la colisión con las paredes. | Aprobada |
| CP-08 | Se detecta la colisión con el cuerpo. | Aprobada |
| CP-09 | El récord permanece guardado. | Aprobada |
| CP-10 | Completar el tablero muestra el mensaje de victoria. | Pendiente de prueba |
