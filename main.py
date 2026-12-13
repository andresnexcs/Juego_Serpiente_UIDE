
import tkinter as tk
import random

# =====================================
# CONFIGURACION DEL JUEGO
# =====================================

ANCHO = 600
ALTO = 400
TAMANO = 20
VELOCIDAD = 120

ventana = tk.Tk()
ventana.title("Juego de la Serpiente - UIDE")
ventana.geometry("800x560")
ventana.resizable(False, False)
ventana.configure(bg="#151515")

# =====================================
# VARIABLES
# =====================================

serpiente = [(300, 200), (280, 200), (260, 200)]
direccion = (TAMANO, 0)
siguiente_direccion = direccion

puntos = 0
pausado = False
terminado = False
after_id = None

# Cargar record anterior
try:
    with open("record.txt", "r") as archivo:
        record = int(archivo.read())
except (FileNotFoundError, ValueError):
    record = 0

# =====================================
# INTERFAZ
# =====================================

titulo = tk.Label(
    ventana,
    text="JUEGO DE LA SERPIENTE",
    font=("Arial", 22, "bold"),
    fg="lime",
    bg="#151515"
)
titulo.pack(pady=10)

marcador = tk.Label(
    ventana,
    text="Puntos: 0   Record: " + str(record),
    font=("Arial", 14, "bold"),
    fg="white",
    bg="#151515"
)
marcador.pack(pady=5)

tablero = tk.Canvas(
    ventana,
    width=ANCHO,
    height=ALTO,
    bg="#101010",
    highlightthickness=2,
    highlightbackground="lime"
)
tablero.pack(pady=10)

# =====================================
# COMIDA
# =====================================

def crear_comida():
    posiciones_libres = [
        (x, y)
        for x in range(0, ANCHO, TAMANO)
        for y in range(0, ALTO, TAMANO)
        if (x, y) not in serpiente
    ]

    if not posiciones_libres:
        return None

    return random.choice(posiciones_libres)


comida = crear_comida()

# =====================================
# DIBUJAR JUEGO
# =====================================

def dibujar():
    tablero.delete("all")

    if comida is not None:
        x, y = comida
        tablero.create_oval(
            x, y, x + TAMANO, y + TAMANO,
            fill="red",
            outline="red"
        )

    for i, (x, y) in enumerate(serpiente):
        color = "lime" if i == 0 else "#32CD32"

        tablero.create_rectangle(
            x, y, x + TAMANO, y + TAMANO,
            fill=color,
            outline="#101010"
        )


def actualizar_marcador():
    marcador.config(
        text=f"Puntos: {puntos}   Record: {record}"
    )


def guardar_record():
    global record

    if puntos > record:
        record = puntos

        with open("record.txt", "w") as archivo:
            archivo.write(str(record))


# =====================================
# CONTROLES
# =====================================

def cambiar_direccion(evento):
    global siguiente_direccion

    teclas = {
        "Up": (0, -TAMANO),
        "Down": (0, TAMANO),
        "Left": (-TAMANO, 0),
        "Right": (TAMANO, 0)
    }

    nueva = teclas.get(evento.keysym)

    if nueva is None:
        return

    if nueva != (-direccion[0], -direccion[1]):
        siguiente_direccion = nueva


ventana.bind("<Up>", cambiar_direccion)
ventana.bind("<Down>", cambiar_direccion)
ventana.bind("<Left>", cambiar_direccion)
ventana.bind("<Right>", cambiar_direccion)

# =====================================
# FINALIZAR PARTIDA
# =====================================

def finalizar_partida(mensaje):
    global terminado

    terminado = True
    guardar_record()
    actualizar_marcador()

    tablero.create_text(
        ANCHO // 2,
        ALTO // 2,
        text=mensaje,
        fill="red" if mensaje == "GAME OVER" else "lime",
        font=("Arial", 32, "bold")
    )

    tablero.create_text(
        ANCHO // 2,
        ALTO // 2 + 45,
        text="Presiona REINICIAR para volver a jugar",
        fill="white",
        font=("Arial", 13)
    )


# =====================================
# MOVIMIENTO DE LA SERPIENTE
# =====================================

def mover():
    global direccion, siguiente_direccion
    global comida, puntos, after_id

    after_id = None

    if pausado or terminado:
        return

    direccion = siguiente_direccion

    cabeza_x, cabeza_y = serpiente[0]
    dx, dy = direccion

    nueva_cabeza = (cabeza_x + dx, cabeza_y + dy)

    comiendo = nueva_cabeza == comida

    # El ultimo segmento se libera si no se come
    cuerpo = serpiente if comiendo else serpiente[:-1]

    # Comprobar colisiones
    if (
        nueva_cabeza[0] < 0
        or nueva_cabeza[0] >= ANCHO
        or nueva_cabeza[1] < 0
        or nueva_cabeza[1] >= ALTO
        or nueva_cabeza in cuerpo
    ):
        finalizar_partida("GAME OVER")
        return

    serpiente.insert(0, nueva_cabeza)

    if comiendo:
        puntos += 10
        comida = crear_comida()

        actualizar_marcador()

        if comida is None:
            finalizar_partida("¡GANASTE!")
            return
    else:
        serpiente.pop()

    dibujar()

    # Programar un solo movimiento pendiente
    after_id = ventana.after(VELOCIDAD, mover)


# =====================================
# PAUSAR Y CONTINUAR
# =====================================

def pausar():
    global pausado, after_id

    if terminado:
        return

    if not pausado:
        pausado = True
        boton_pausa.config(text="CONTINUAR")

        if after_id is not None:
            ventana.after_cancel(after_id)
            after_id = None

        tablero.create_text(
            ANCHO // 2,
            ALTO // 2,
            text="PAUSA",
            fill="yellow",
            font=("Arial", 30, "bold")
        )

    else:
        pausado = False
        boton_pausa.config(text="PAUSAR")
        mover()


# =====================================
# REINICIAR PARTIDA
# =====================================

def reiniciar():
    global serpiente, direccion, siguiente_direccion
    global puntos, pausado, terminado, comida, after_id

    # Cancelar cualquier movimiento anterior
    if after_id is not None:
        ventana.after_cancel(after_id)
        after_id = None

    # Restablecer variables
    serpiente = [(300, 200), (280, 200), (260, 200)]
    direccion = (TAMANO, 0)
    siguiente_direccion = direccion

    puntos = 0
    pausado = False
    terminado = False

    comida = crear_comida()

    boton_pausa.config(text="PAUSAR")

    actualizar_marcador()
    dibujar()
    mover()


# =====================================
# BOTONES
# =====================================

botones = tk.Frame(ventana, bg="#151515")
botones.pack(pady=5)

boton_pausa = tk.Button(
    botones,
    text="PAUSAR",
    command=pausar,
    font=("Arial", 11, "bold"),
    bg="#333333",
    fg="white",
    width=12
)
boton_pausa.pack(side="left", padx=10)

boton_reiniciar = tk.Button(
    botones,
    text="REINICIAR",
    command=reiniciar,
    font=("Arial", 11, "bold"),
    bg="green",
    fg="white",
    width=12
)
boton_reiniciar.pack(side="left", padx=10)

instrucciones = tk.Label(
    ventana,
    text="Usa las flechas | Come la comida roja | Evita chocar",
    font=("Arial", 10),
    fg="white",
    bg="#151515"
)
instrucciones.pack(pady=5)

# =====================================
# INICIAR JUEGO
# =====================================

dibujar()
mover()

ventana.mainloop()
