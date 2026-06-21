from linear import menu_linear
from color_space import menu_color_space
from transformasi import menu_transformasi



def main():
    while True:
        print("\n" + "="*45)
        print("   FINAL PROJECT GRAFIKA KOMPUTER 2025/2026")
        print("="*45)
        print("  Pilih Materi:")
        print("  1. Linear (Algoritma DDA)")
        print("  2. Color Space (RGB <-> HSV)")
        print("  3. Transformasi 2D")
        print("  0. Keluar")
        print("="*45)

        pilihan = input("  Masukkan pilihan (0-3): ").strip()

        if pilihan == "1":
            menu_linear()
        elif pilihan == "2":
            menu_color_space()
        elif pilihan == "3":
            menu_transformasi()
        elif pilihan == "0":
            print("\n  Program selesai. Terima kasih!")
            break
        else:
            print("\n  ❌ Pilihan tidak valid! Coba lagi.")

main()