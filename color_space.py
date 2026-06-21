from visualisasi import visualisasi_color
from utils import input_angka


def rgb_to_hsv(r, g, b):
    print("\n--- PROSES KONVERSI RGB ke HSV ---")

    r1 = r / 255
    g1 = g / 255
    b1 = b / 255

    print(f"  Normalisasi:")
    print(f"  R' = {r}/255 = {round(r1, 4)}")
    print(f"  G' = {g}/255 = {round(g1, 4)}")
    print(f"  B' = {b}/255 = {round(b1, 4)}")

    cmax = max(r1, g1, b1)
    cmin = min(r1, g1, b1)
    delta = cmax - cmin

    print(f"\n  Cmax  = {round(cmax, 4)}")
    print(f"  Cmin  = {round(cmin, 4)}")
    print(f"  Delta = {round(delta, 4)}")

    if delta == 0:
        h = 0
    elif cmax == r1:
        h = 60 * (((g1 - b1) / delta) % 6)
    elif cmax == g1:
        h = 60 * (((b1 - r1) / delta) + 2)
    else:
        h = 60 * (((r1 - g1) / delta) + 4)

    if cmax == 0:
        s = 0
    else:
        s = delta / cmax

    v = cmax

    h = round(h, 2)
    s = round(s * 100, 2)
    v = round(v * 100, 2)

    print(f"\n  Hasil:")
    print(f"  H (Hue)        = {h}°")
    print(f"  S (Saturation) = {s}%")
    print(f"  V (Value)      = {v}%")

    return h, s, v


def hsv_to_rgb(h, s, v):
    print("\n--- PROSES KONVERSI HSV ke RGB ---")

    s1 = s / 100
    v1 = v / 100

    print(f"  Normalisasi:")
    print(f"  S' = {s}/100 = {round(s1, 4)}")
    print(f"  V' = {v}/100 = {round(v1, 4)}")

    c = v1 * s1
    x = c * (1 - abs((h / 60) % 2 - 1))
    m = v1 - c

    print(f"\n  C = {round(c, 4)}")
    print(f"  X = {round(x, 4)}")
    print(f"  m = {round(m, 4)}")

    if 0 <= h < 60:
        r1, g1, b1 = c, x, 0
    elif 60 <= h < 120:
        r1, g1, b1 = x, c, 0
    elif 120 <= h < 180:
        r1, g1, b1 = 0, c, x
    elif 180 <= h < 240:
        r1, g1, b1 = 0, x, c
    elif 240 <= h < 300:
        r1, g1, b1 = x, 0, c
    else:
        r1, g1, b1 = c, 0, x

    r = round((r1 + m) * 255)
    g = round((g1 + m) * 255)
    b = round((b1 + m) * 255)

    print(f"\n  Hasil:")
    print(f"  R = {r}")
    print(f"  G = {g}")
    print(f"  B = {b}")

    return r, g, b


def menu_color_space():
    while True:
        print("\n" + "="*45)
        print("       COLOR SPACE - RGB <-> HSV")
        print("="*45)
        print("  1. RGB  →  HSV")
        print("  2. HSV  →  RGB")
        print("  0. Kembali ke menu utama")
        print("="*45)

        pilihan = input("  Masukkan pilihan (0-2): ").strip()

        if pilihan == "1":
            print("\n  Masukkan nilai RGB (0-255):")
            r = input_angka("  R = ", min_val=0, max_val=255)
            g = input_angka("  G = ", min_val=0, max_val=255)
            b = input_angka("  B = ", min_val=0, max_val=255)
            print(f"\n  Input: RGB({r}, {g}, {b})")

            h, s, v = rgb_to_hsv(r, g, b)

            r_clamp = max(0, min(255, r))
            g_clamp = max(0, min(255, g))
            b_clamp = max(0, min(255, b))
            rgb_hex = f"#{r_clamp:02x}{g_clamp:02x}{b_clamp:02x}"
            val_in  = f"R = {r}\nG = {g}\nB = {b}"
            val_out = f"H = {h}°\nS = {s}%\nV = {v}%"

            tampil = input("\n  Tampilkan visualisasi grafis? (y/n): ").strip().lower()
            if tampil == "y":
                print("  Membuka jendela visualisasi...")
                visualisasi_color("RGB", val_in, "HSV", val_out, rgb_hex)

            input("\n  Tekan Enter untuk kembali...")

        elif pilihan == "2":
            print("\n  Masukkan nilai HSV:")
            h = input_angka("  H (0-360) = ", tipe=float, min_val=0, max_val=360)
            s = input_angka("  S (0-100) = ", tipe=float, min_val=0, max_val=100)
            v = input_angka("  V (0-100) = ", tipe=float, min_val=0, max_val=100)
            print(f"\n  Input: HSV({h}°, {s}%, {v}%)")

            r, g, b = hsv_to_rgb(h, s, v)

            r_clamp = max(0, min(255, r))
            g_clamp = max(0, min(255, g))
            b_clamp = max(0, min(255, b))
            rgb_hex = f"#{r_clamp:02x}{g_clamp:02x}{b_clamp:02x}"
            val_in  = f"H = {h}°\nS = {s}%\nV = {v}%"
            val_out = f"R = {r}\nG = {g}\nB = {b}"

            tampil = input("\n  Tampilkan visualisasi grafis? (y/n): ").strip().lower()
            if tampil == "y":
                print("  Membuka jendela visualisasi...")
                visualisasi_color("HSV", val_in, "RGB", val_out, rgb_hex)

            input("\n  Tekan Enter untuk kembali...")

        elif pilihan == "0":
            break
        else:
            print("\n  ❌ Pilihan tidak valid!")