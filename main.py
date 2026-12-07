import os
import sys
import time

import requests

# URL de la API
API_URL = "https://api-colombia.com/api/v1/TypicalDish"

# ── Estilos visuales (solo decoración) ──
RESET    = "\033[0m"
BOLD     = "\033[1m"
DIM      = "\033[2m"
ROJO     = "\033[91m"
VERDE    = "\033[92m"
AMARILLO = "\033[93m"
CIAN     = "\033[96m"
MAGENTA  = "\033[95m"
ANCHO    = 55

# Activa los colores ANSI en el cmd clásico de Windows
os.system("")


# ── Funciones de animación ──
def escribir(texto, velocidad=0.02, color=""):
    """Efecto máquina de escribir."""
    sys.stdout.write(color)
    for letra in texto:
        sys.stdout.write(letra)
        sys.stdout.flush()
        time.sleep(velocidad)
    sys.stdout.write(RESET + "\n")
    sys.stdout.flush()


def barra_carga(texto="Cargando", duracion=1.5, largo=30):
    """Barra de progreso animada."""
    for i in range(largo + 1):
        llena = "█" * i
        vacia = "░" * (largo - i)
        porcentaje = int(i / largo * 100)
        sys.stdout.write(
            f"\r{CIAN}{texto} {AMARILLO}[{VERDE}{llena}{DIM}{vacia}{RESET}"
            f"{AMARILLO}]{RESET} {BOLD}{porcentaje}%{RESET}"
        )
        sys.stdout.flush()
        time.sleep(duracion / largo)
    print()


def spinner(texto="Conectando con la API", duracion=1.5):
    """Spinner giratorio."""
    frames = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]
    fin = time.time() + duracion
    i = 0
    while time.time() < fin:
        sys.stdout.write(f"\r{CIAN}{frames[i % len(frames)]} {texto}...{RESET}")
        sys.stdout.flush()
        time.sleep(0.08)
        i += 1
    sys.stdout.write("\r" + " " * (len(texto) + 10) + "\r")
    sys.stdout.flush()


def limpiar():
    """Limpia la pantalla."""
    os.system("cls" if os.name == "nt" else "clear")


# Obtener todos los platos de la API
def get_all_dishes():
    response = requests.get(API_URL, timeout=15)
    response.raise_for_status()

    return response.json()


# Obtener un plato específico por su ID
def dish_fetch(num):
    dishes = get_all_dishes()

    for dish in dishes:
        if dish.get("id") == num:
            return dish

    return None


# Mostrar todos los platos
def mostrar_platos(dishes):
    print(f"\n{AMARILLO}╔{'═' * ANCHO}╗{RESET}")
    print(f"{AMARILLO}║{RESET}{BOLD}{MAGENTA}{'PLATOS TÍPICOS DE COLOMBIA'.center(ANCHO)}{RESET}{AMARILLO}║{RESET}")
    print(f"{AMARILLO}╠{'═' * ANCHO}╣{RESET}")
    print(f"{AMARILLO}║{RESET}{DIM}{'ID  │  Nombre'.center(ANCHO)}{RESET}{AMARILLO}║{RESET}")
    print(f"{AMARILLO}╚{'═' * ANCHO}╝{RESET}\n")

    # Efecto cascada: cada plato aparece uno tras otro
    for dish in dishes:
        print(f'  {VERDE}{BOLD}{str(dish.get("id")).rjust(3)}{RESET} {AMARILLO}│{RESET} 🍴 {CIAN}{dish.get("name")}{RESET}')
        time.sleep(0.05)

    print(f"\n{AMARILLO}{'─' * (ANCHO + 2)}{RESET}")


# Mostrar detalles de un plato
def mostrar_detalles(dish):
    department = dish.get("department") or {}

    print(f"\n{AMARILLO}╔{'═' * ANCHO}╗{RESET}")
    print(f"{AMARILLO}║{RESET}{BOLD}{MAGENTA}{'DETALLES DEL PLATO'.center(ANCHO)}{RESET}{AMARILLO}║{RESET}")
    print(f"{AMARILLO}╚{'═' * ANCHO}╝{RESET}")

    print(f'\n  🆔 {BOLD}{AMARILLO}ID:{RESET} {dish.get("id")}')
    time.sleep(0.15)
    print(f'  🍲 {BOLD}{AMARILLO}Nombre:{RESET} {BOLD}{CIAN}{dish.get("name")}{RESET}')
    time.sleep(0.15)
    print(f'  📍 {BOLD}{AMARILLO}Departamento:{RESET} {department.get("name", "No disponible")}')
    time.sleep(0.15)

    # Descripción con efecto máquina de escribir
    print(f"\n  {MAGENTA}{BOLD}📖 Descripción{RESET}")
    print(f"  {AMARILLO}{'─' * 20}{RESET}")
    sys.stdout.write("  ")
    escribir(str(dish.get("description", "No disponible")), 0.01)

    # Ingredientes con efecto máquina de escribir
    print(f"\n  {MAGENTA}{BOLD}🥘 Ingredientes{RESET}")
    print(f"  {AMARILLO}{'─' * 20}{RESET}")
    sys.stdout.write("  ")
    escribir(str(dish.get("ingredients", "No disponibles")), 0.01)

    print(f"\n  {MAGENTA}{BOLD}🖼️  Imagen{RESET}")
    print(f"  {AMARILLO}{'─' * 20}{RESET}")
    print(f'  {DIM}{dish.get("imageUrl", "No disponible")}{RESET}')

    print(f"\n{AMARILLO}{'═' * (ANCHO + 2)}{RESET}")


# Función principal
def main():
    limpiar()

    # Banner de bienvenida
    print(f"\n{AMARILLO}╔{'═' * ANCHO}╗{RESET}")
    time.sleep(0.1)
    print(f"{AMARILLO}║{RESET}{' ' * ANCHO}{AMARILLO}║{RESET}")
    time.sleep(0.1)
    print(f"{AMARILLO}║{RESET}{BOLD}{MAGENTA}{'SABORES DE COLOMBIA'.center(ANCHO)}{RESET}{AMARILLO}║{RESET}")
    time.sleep(0.1)
    print(f"{AMARILLO}║{RESET}{CIAN}{'~ Gastronomía colombiana ~'.center(ANCHO)}{RESET}{AMARILLO}║{RESET}")
    time.sleep(0.1)
    print(f"{AMARILLO}║{RESET}{' ' * ANCHO}{AMARILLO}║{RESET}")
    time.sleep(0.1)
    print(f"{AMARILLO}╚{'═' * ANCHO}╝{RESET}\n")

    spinner("Conectando con la API", 1.5)

    try:
        dishes = get_all_dishes()
        barra_carga("Cargando platos", 1.2)
        print(f"\n{VERDE}✔ Se cargaron {BOLD}{len(dishes)}{RESET}{VERDE} platos correctamente.{RESET}")

    except requests.RequestException as error:
        print(f"\n{ROJO}{BOLD}✘ Error al conectar con la API.{RESET}")
        print(f"{DIM}  Detalle: {error}{RESET}")
        return

    while True:
        ancho = 44
        print(f"\n{AMARILLO}╔{'═' * ancho}╗{RESET}")
        print(f"{AMARILLO}║{RESET}{BOLD}{MAGENTA}{'MENÚ PRINCIPAL'.center(ancho)}{RESET}{AMARILLO}║{RESET}")
        print(f"{AMARILLO}╠{'═' * ancho}╣{RESET}")
        print(f"{AMARILLO}║{RESET}{' ' * ancho}{AMARILLO}║{RESET}")
        print(f"{AMARILLO}║{RESET}  {VERDE}[1]{RESET} 📋  Mostrar todos los platos{' ' * 10}{AMARILLO}║{RESET}")
        print(f"{AMARILLO}║{RESET}  {VERDE}[2]{RESET} 🔍  Consultar detalles de un plato{' ' * 3}{AMARILLO}║{RESET}")
        print(f"{AMARILLO}║{RESET}  {ROJO}[0]{RESET} 🚪  Salir{' ' * 29}{AMARILLO}║{RESET}")
        print(f"{AMARILLO}║{RESET}{' ' * ancho}{AMARILLO}║{RESET}")
        print(f"{AMARILLO}╚{'═' * ancho}╝{RESET}")

        option = input(f"\n{CIAN}👉 Selecciona una opción: {RESET}")

        if option == "1":
            mostrar_platos(dishes)

        elif option == "2":
            try:
                dish_id = int(input(f"\n{CIAN}🔎 Ingresa el ID del plato: {RESET}"))

                selected_dish = next(
                    (dish for dish in dishes
                     if dish.get("id") == dish_id),
                    None
                )

                if selected_dish:
                    spinner("Buscando plato", 0.8)
                    mostrar_detalles(selected_dish)
                else:
                    print(f"\n{ROJO}✘ No se encontró un plato con ese ID.{RESET}")

            except ValueError:
                print(f"\n{ROJO}✘ Por favor, ingresa un número válido.{RESET}")

        elif option == "0":
            escribir("\n👋 ¡Gracias por visitar Sabores de Colombia!", 0.03, MAGENTA + BOLD)
            escribir("   Buen provecho 🇨🇴\n", 0.05, DIM)
            break

        else:
            print(f"\n{AMARILLO}⚠ Opción inválida. Intenta nuevamente.{RESET}")


if __name__ == "__main__":
    main()