import os
import time

# ===== COLORES ANSI =====
RESET = "\033[0m"
WHITE = "\033[47m"
RED = "\033[41m"
GREEN = "\033[32m"
BLUE_BG = "\033[44m"

# ===== 1. BANDERA DE JAPÓN =====
def draw_flag_japan():
    width = 30
    height = 15
    cx, cy = width // 2, height // 2
    r = 4

    for y in range(height):
        for x in range(width):
            if (x - cx) ** 2 + (y - cy) ** 2 <= r ** 2:
                print(RED + " " + RESET, end="")
            else:
                print(WHITE + " " + RESET, end="")
        print()

# ===== 2. PATRÓN REPETITIVO (g) =====
def draw_pattern():
    for _ in range(10):
        print(GREEN + "g " * 20 + RESET)

# ===== 3. GRÁFICA y = 3x (1er cuadrante) =====
def draw_function():
    height = 9
    width = 20

    for y in reversed(range(height)):
        for x in range(width):
            if y == 3 * x:
                print("\033[31m*\033[0m", end="")
            else:
                print(" ", end="")
        print()

# ===== 4. DIAGRAMA DESDE sequence.txt =====
def draw_diagram():
    with open("sequence.txt") as f:
        nums = list(map(int, f.read().split()))

    # solo números menores que -5
    filtered = [n for n in nums if n < -5]

    total = sum(abs(n) for n in filtered)

    print("\nDiagrama:\n")
    for n in filtered:
        percent = abs(n) / total * 100
        bars = int(percent // 2)
        print(f"{n:>4}: {BLUE_BG}{' ' * bars}{RESET} {percent:.1f}%")

# ===== 5. ANIMACIÓN =====
def animation():
    frames = [
        "  g   \n g g  \n  g   ",
        " g g  \n  g   \n g g  ",
        "  g   \n g g  \n  g   "
    ]

    for _ in range(2):
        for frame in frames:
            os.system("cls" if os.name == "nt" else "clear")
            print(frame)
            time.sleep(0.5)

# ===== EJECUCIÓN =====
os.system("cls" if os.name == "nt" else "clear")

print("Bandera de Japón:\n")
draw_flag_japan()

print("\nPatrón:\n")
draw_pattern()

print("\nGráfica y = 3x:\n")
draw_function()