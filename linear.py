from visualisasi import visualisasi_dda
from utils import input_angka


def dda(x1, y1, x2, y2):
    print("\n--- PROSES ALGORITMA DDA ---")

    dx = x2 - x1
    dy = y2 - y1

    print(f"  dx = {x2} - {x1} = {dx}")
    print(f"  dy = {y2} - {y1} = {dy}")

    if abs(dx) >= abs(dy):
        steps = abs(dx)
    else:
        steps = abs(dy)

    print(f"  Steps = {steps}")

    if steps == 0:
        return [(x1, y1)]

    x_increment = dx / steps
    y_increment = dy / steps

    print(f"  x_increment = {dx}/{steps} = {round(x_increment, 4)}")
    print(f"  y_increment = {dy}/{steps} = {round(y_increment, 4)}")

    x = x1
    y = y1

    titik_titik = [(x, y)]

    print("\n  Titik-titik hasil DDA:")
    print("  " + "-"*25)
    print(f"  {'Step':<6} {'X':<10} {'Y':<10}")
    print("  " + "-"*25)
    print(f"  {'0':<6} {round(x):<10} {round(y):<10}")

    for i in range(1, steps + 1):
        x += x_increment
        y += y_increment
        titik_titik.append((x, y))
        print(f"  {i:<6} {round(x):<10} {round(y):<10}")

    print("  " + "-"*25)
    print(f"\n  ✅ Total titik yang dihasilkan: {steps + 1} titik")

    return titik_titik


def menu_linear():
    print("\n" + "="*45)
    print("       ALGORITMA LINEAR - DDA")
    print("="*45)

    print("\n  Masukkan titik awal:")
    x1 = input_angka("  x1 = ")
    y1 = input_angka("  y1 = ")

    print("\n  Masukkan titik akhir:")
    x2 = input_angka("  x2 = ")
    y2 = input_angka("  y2 = ")

    print(f"\n  Input: ({x1},{y1}) --> ({x2},{y2})")

    titik_titik = dda(x1, y1, x2, y2)

    tampil = input("\n  Tampilkan visualisasi grafis? (y/n): ").strip().lower()
    if tampil == "y":
        print("  Membuka jendela visualisasi...")
        visualisasi_dda(titik_titik, x1, y1, x2, y2)

    input("\n  Tekan Enter untuk kembali ke menu...")