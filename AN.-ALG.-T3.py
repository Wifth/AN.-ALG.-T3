LAB = [
    [1,  1,  1,  1,  0,  1,  1,  1,  1],
    [-2, 0,  0, -1,  0,  1,  0,  1,  0],
    [1,  1,  0,  1,  1,  1,  0,  1,  0],
    [0,  1,  0, -1,  0,  0,  0, -1,  0],
    [1,  1,  1,  1,  1,  1,  1,  1,  0],
    [-1, 0,  0,  0,  0,  0,  0,  1,  1],
    [1,  1,  1,  1, -1,  1,  1,  1,  0],
    [1,  0,  0,  1,  0,  1,  0,  1,  0],
    [1,  1, -1,  1,  1,  1,  0,  1,  1],
]
FILAS = len(LAB)
COLS = len(LAB[0])
INICIO = (8, 0)
FINAL = (0, 0)
VIDAS_INICIALES = 3

def simbolo_lab(valor, fila, col):
    if (fila, col) == FINAL:
        return ' F'
    if (fila, col) == INICIO:
        return ' I'
    return f'{valor:2}'

def imprimir_laberinto(mat, titulo="Laberinto"):
    print(f"\n{'═'*50}")
    print(f"  {titulo}")
    print(f"{'═'*50}")
    print("     " + "  ".join(f"C{c}" for c in range(COLS)))
    print("    " + "───" * COLS)
    for f in range(FILAS):
        fila_str = f"F{f} │"
        for c in range(COLS):
            fila_str += simbolo_lab(mat[f][c], f, c) + " "
        print(fila_str)
    print()

def imprimir_solucion(res, lab, vidas_hist):
    print("      CAMINO (* = ruta tomada)")
    print(f"{'═'*40}")
    print("     " + "  ".join(f"C{c}" for c in range(COLS)))
    print("    " + "───" * COLS)
    for f in range(FILAS):
        fila_str = f"F{f} │"
        for c in range(COLS):
            if (f, c) == FINAL:
                marca = ' F'
            elif (f, c) == INICIO:
                marca = ' I'
            elif res[f][c] == 1:
                marca = ' *'
            elif lab[f][c] == 0:
                marca = ' ⏹︎'
            else:
                marca = f'{lab[f][c]:2}'
            fila_str += marca + " "
        print(fila_str)
    print()

def imprimir_paso(res, f_actual, c_actual, vidas):
    print(f"\n── Ratón en ({f_actual},{c_actual}) │ Vidas: {vidas} ──")
    print("     " + "  ".join(f"C{c}" for c in range(COLS)))
    print("    " + "───" * COLS)
    for f in range(FILAS):
        fila_str = f"F{f} │"
        for c in range(COLS):
            if f == f_actual and c == c_actual:
                marca = ' @'
            elif (f, c) == FINAL:
                marca = ' F'
            elif (f, c) == INICIO:
                marca = ' I'
            elif res[f][c] == 1:
                marca = ' ·'
            else:
                marca = f'{LAB[f][c]:2}'
            fila_str += marca + " "
        print(fila_str)

def validar(lab, f, c, res, vidas):
    if f < 0 or f >= FILAS:
        return False
    if c < 0 or c >= COLS:
        return False
    if lab[f][c] == 0:
        return False
    if res[f][c] == 1:
        return False
    costo = min(lab[f][c], 0)
    vidas_resultantes = vidas + costo
    if vidas_resultantes < 1:
        return False
    return True

def laberinto(lab, res, f, c, vidas):
    if (f, c) == FINAL:
        res[f][c] = 1
        imprimir_paso(res, f, c, vidas)
        return True

    if not validar(lab, f, c, res, vidas):
        return False

    res[f][c] = 1
    costo = min(lab[f][c], 0)
    vidas_nuevas = vidas + costo
    imprimir_paso(res, f, c, vidas_nuevas)
    movimientos = [
        (f + 1, c,     "Abajo"),
        (f,     c + 1, "Derecha"),
        (f - 1, c,     "Arriba"),
        (f,     c - 1, "Izquierda"),
    ]
    for nf, nc, direccion in movimientos:
        if laberinto(lab, res, nf, nc, vidas_nuevas):
            return True

    res[f][c] = 0
    print(f"\nRegresando desde ({f},{c}) │ Retomando con {vidas} vida(s)")
    return False

print("\n" + "╔" + "═"*48 + "╗")
print("║" + " LABERINTO ".center(48) + "║")
print("╚" + "═"*48 + "╝")
print(f"  Inicio: Fila {INICIO[0]}, Col. {INICIO[1]}")
print(f"  Final: Fila {FINAL[0]},  Col. {FINAL[1]}")
print(f"  Vidas iniciales: {VIDAS_INICIALES}")
print("  Orden de movimiento: Abajo / Derecha / Arriba / Izquierda")
print("  Leyenda: (@) Ratón     (·) Visitado     (*) Ruta final     (⏹︎) Pared")
input("\n  Presiona ENTER para iniciar la búsqueda...")

imprimir_laberinto(LAB, "LABERINTO ORIGINAL")
res = [[0] * COLS for _ in range(FILAS)]
print("\n" + "─"*40)
print("  INICIANDO BÚSQUEDA…")
print("─"*40)
fi, ci = INICIO
exito = laberinto(LAB, res, fi, ci, VIDAS_INICIALES)
print("\n" + "═"*40)
if exito:
    print("  ✅  ¡El Ratón escapó del laberinto!")
else:
    print("  ❌  El Ratón no encontró una salida viable.")

imprimir_solucion(res, LAB, None)