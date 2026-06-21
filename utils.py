def input_angka(pesan, tipe=int, min_val=None, max_val=None):
    while True:
        try:
            nilai = tipe(input(pesan))
            if min_val is not None and nilai < min_val:
                print(f"  ❌ Nilai minimal {min_val}!")
                continue
            if max_val is not None and nilai > max_val:
                print(f"  ❌ Nilai maksimal {max_val}!")
                continue
            return nilai
        except ValueError:
            print("  ❌ Input tidak valid! Masukkan angka yang sesuai.")
