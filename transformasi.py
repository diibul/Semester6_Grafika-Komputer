import math
from visualisasi import visualisasi_transformasi
from utils import input_angka


def input_titik():
    n = input_angka("  Jumlah titik: ", min_val=1)
    titik = []
    for i in range(n):
        x = input_angka(f"  Titik {i+1} - x: ", tipe=float)
        y = input_angka(f"  Titik {i+1} - y: ", tipe=float)
        titik.append((x, y))
    return titik

def tampilkan_titik(label, titik):
    print(f"\n  {label}:")
    for i, (x, y) in enumerate(titik):
        print(f"  Titik {i+1} = ({round(x, 4)}, {round(y, 4)})")

def translasi(titik):
    print("\n--- PROSES TRANSLASI ---")
    tx = input_angka("  Nilai tx (geser X): ", tipe=float)
    ty = input_angka("  Nilai ty (geser Y): ", tipe=float)

    print(f"\n  tx = {tx}, ty = {ty}")
    print("\n  Rumus: x' = x + tx  |  y' = y + ty")
    print("  " + "-"*35)

    hasil = []
    for i, (x, y) in enumerate(titik):
        xb = x + tx
        yb = y + ty
        print(f"  Titik {i+1}: ({x}+{tx}, {y}+{ty}) = ({round(xb,4)}, {round(yb,4)})")
        hasil.append((xb, yb))

    tampilkan_titik("✅ Hasil Translasi", hasil)
    return hasil

def scaling(titik):
    print("\n--- PROSES SCALING ---")
    sx = input_angka("  Nilai sx (skala X): ", tipe=float)
    sy = input_angka("  Nilai sy (skala Y): ", tipe=float)

    print(f"\n  sx = {sx}, sy = {sy}")
    print("\n  Rumus: x' = x * sx  |  y' = y * sy")
    print("  " + "-"*35)

    hasil = []
    for i, (x, y) in enumerate(titik):
        xb = x * sx
        yb = y * sy
        print(f"  Titik {i+1}: ({x}*{sx}, {y}*{sy}) = ({round(xb,4)}, {round(yb,4)})")
        hasil.append((xb, yb))

    tampilkan_titik("✅ Hasil Scaling", hasil)
    return hasil

def rotasi(titik):
    print("\n--- PROSES ROTASI ---")
    sudut = input_angka("  Sudut rotasi (derajat): ", tipe=float)
    rad = math.radians(sudut)

    print(f"\n  Sudut = {sudut}° = {round(rad, 4)} radian")
    print(f"  cos({sudut}°) = {round(math.cos(rad), 4)}")
    print(f"  sin({sudut}°) = {round(math.sin(rad), 4)}")
    print("\n  Rumus: x' = x*cos - y*sin  |  y' = x*sin + y*cos")
    print("  " + "-"*40)

    hasil = []
    for i, (x, y) in enumerate(titik):
        xb = x * math.cos(rad) - y * math.sin(rad)
        yb = x * math.sin(rad) + y * math.cos(rad)
        print(f"  Titik {i+1}: ({round(xb,4)}, {round(yb,4)})")
        hasil.append((xb, yb))

    tampilkan_titik("✅ Hasil Rotasi", hasil)
    return hasil

def refleksi(titik):
    print("\n--- PROSES REFLEKSI ---")
    print("  Pilih sumbu refleksi:")
    print("  1. Sumbu X")
    print("  2. Sumbu Y")
    print("  3. Garis y = x")
    sumbu = input("  Pilihan: ")

    hasil = []
    judul = ""

    if sumbu == "1":
        judul = "Refleksi Sumbu X"
        print("\n  Rumus: x' = x  |  y' = -y")
        print("  " + "-"*35)
        for i, (x, y) in enumerate(titik):
            xb, yb = x, -y
            print(f"  Titik {i+1}: ({round(xb,4)}, {round(yb,4)})")
            hasil.append((xb, yb))
        tampilkan_titik("✅ Hasil Refleksi Sumbu X", hasil)

    elif sumbu == "2":
        judul = "Refleksi Sumbu Y"
        print("\n  Rumus: x' = -x  |  y' = y")
        print("  " + "-"*35)
        for i, (x, y) in enumerate(titik):
            xb, yb = -x, y
            print(f"  Titik {i+1}: ({round(xb,4)}, {round(yb,4)})")
            hasil.append((xb, yb))
        tampilkan_titik("✅ Hasil Refleksi Sumbu Y", hasil)

    elif sumbu == "3":
        judul = "Refleksi y = x"
        print("\n  Rumus: x' = y  |  y' = x")
        print("  " + "-"*35)
        for i, (x, y) in enumerate(titik):
            xb, yb = y, x
            print(f"  Titik {i+1}: ({round(xb,4)}, {round(yb,4)})")
            hasil.append((xb, yb))
        tampilkan_titik("✅ Hasil Refleksi y=x", hasil)

    else:
        print("  ❌ Pilihan tidak valid!")
        return None, ""

    return hasil, judul

def shearing(titik):
    print("\n--- PROSES SHEARING ---")
    print("  Pilih arah shearing:")
    print("  1. Shearing X")
    print("  2. Shearing Y")
    arah = input("  Pilihan: ")

    hasil = []
    judul = ""

    if arah == "1":
        judul = "Shearing X"
        shx = input_angka("  Nilai shx: ", tipe=float)
        print(f"\n  Rumus: x' = x + shx*y  |  y' = y")
        print("  " + "-"*35)
        for i, (x, y) in enumerate(titik):
            xb = x + shx * y
            yb = y
            print(f"  Titik {i+1}: ({round(xb,4)}, {round(yb,4)})")
            hasil.append((xb, yb))
        tampilkan_titik("✅ Hasil Shearing X", hasil)

    elif arah == "2":
        judul = "Shearing Y"
        shy = input_angka("  Nilai shy: ", tipe=float)
        print(f"\n  Rumus: x' = x  |  y' = y + shy*x")
        print("  " + "-"*35)
        for i, (x, y) in enumerate(titik):
            xb = x
            yb = y + shy * x
            print(f"  Titik {i+1}: ({round(xb,4)}, {round(yb,4)})")
            hasil.append((xb, yb))
        tampilkan_titik("✅ Hasil Shearing Y", hasil)

    else:
        print("  ❌ Pilihan tidak valid!")
        return None, ""

    return hasil, judul

def menu_transformasi():
    while True:
        print("\n" + "="*45)
        print("         TRANSFORMASI 2D")
        print("="*45)
        print("  1. Translasi")
        print("  2. Scaling")
        print("  3. Rotasi")
        print("  4. Refleksi")
        print("  5. Shearing")
        print("  0. Kembali ke menu utama")
        print("="*45)

        pilihan = input("  Masukkan pilihan (0-5): ").strip()

        if pilihan == "0":
            break
        elif pilihan in ["1", "2", "3", "4", "5"]:
            print("\n  Masukkan titik-titik:")
            titik = input_titik()
            tampilkan_titik("Input Titik", titik)

            hasil = None
            judul = ""

            if pilihan == "1":
                hasil = translasi(titik)
                judul = "Translasi"
            elif pilihan == "2":
                hasil = scaling(titik)
                judul = "Scaling"
            elif pilihan == "3":
                hasil = rotasi(titik)
                judul = "Rotasi"
            elif pilihan == "4":
                hasil, judul = refleksi(titik)
            elif pilihan == "5":
                hasil, judul = shearing(titik)

            if hasil:
                tampil = input("\n  Tampilkan visualisasi grafis? (y/n): ").strip().lower()
                if tampil == "y":
                    print("  Membuka jendela visualisasi...")
                    visualisasi_transformasi(titik, hasil, judul)

            input("\n  Tekan Enter untuk kembali...")
        else:
            print("\n  ❌ Pilihan tidak valid!")