import tkinter as tk

def visualisasi_dda(titik_titik, x1, y1, x2, y2):
    root = tk.Tk()
    root.title("Visualisasi DDA")
    root.configure(bg="#1e1e2e")
    root.resizable(False, False)

    W, H = 520, 580

    tk.Label(root, text="Visualisasi Algoritma DDA",
             bg="#1e1e2e", fg="white", font=("Consolas", 13, "bold")).pack(pady=(10, 0))
    tk.Label(root, text=f"Titik ({x1},{y1}) → ({x2},{y2})",
             bg="#1e1e2e", fg="#aaaaaa", font=("Consolas", 9)).pack()

    canvas = tk.Canvas(root, width=W, height=H - 80, bg="#12121e", highlightthickness=0)
    canvas.pack(padx=10, pady=5)

    px_list = [round(p[0]) for p in titik_titik]
    py_list = [round(p[1]) for p in titik_titik]

    mn_x = min(px_list) - 1
    mx_x = max(px_list) + 1
    mn_y = min(py_list) - 1
    mx_y = max(py_list) + 1

    cols = mx_x - mn_x + 1
    rows = mx_y - mn_y + 1

    cell = min((W - 40) // max(cols, 1), (H - 120) // max(rows, 1))
    cell = max(8, min(40, cell))

    ox = (W - cols * cell) // 2
    oy = (H - 80 - rows * cell) // 2

    for r in range(rows + 1):
        yy = oy + r * cell
        canvas.create_line(ox, yy, ox + cols * cell, yy, fill="#2a2a4a")
    for c in range(cols + 1):
        xx = ox + c * cell
        canvas.create_line(xx, oy, xx, oy + rows * cell, fill="#2a2a4a")

    if cell >= 16:
        for c in range(cols):
            xx = ox + c * cell + cell // 2
            canvas.create_text(xx, oy - 10, text=str(mn_x + c),
                               fill="#666688", font=("Consolas", 7))
        for r in range(rows):
            yy = oy + r * cell + cell // 2
            canvas.create_text(ox - 12, yy, text=str(mx_y - r),
                               fill="#666688", font=("Consolas", 7))

    plotted = list(dict.fromkeys((round(p[0]), round(p[1])) for p in titik_titik))

    for idx, (px, py) in enumerate(plotted):
        c = px - mn_x
        r = mx_y - py
        if 0 <= c < cols and 0 <= r < rows:
            x1r = ox + c * cell + 2
            y1r = oy + r * cell + 2
            x2r = x1r + cell - 4
            y2r = y1r + cell - 4

            if idx == 0:
                color = "#00cc66"
            elif idx == len(plotted) - 1:
                color = "#cc4444"
            else:
                color = "#4477ff"

            canvas.create_rectangle(x1r, y1r, x2r, y2r, fill=color, outline="")
            if cell >= 18:
                canvas.create_text((x1r + x2r) // 2, (y1r + y2r) // 2,
                                   text=f"({px},{py})", fill="white", font=("Consolas", 6))

    info = tk.Frame(root, bg="#1e1e2e")
    info.pack()
    for color, label in [("#00cc66", "Start"), ("#4477ff", f"DDA ({len(plotted)} titik)"), ("#cc4444", "End")]:
        tk.Label(info, text=f"■ {label}  ", bg="#1e1e2e", fg=color, font=("Consolas", 9)).pack(side="left")

    tk.Button(root, text="  Tutup  ", command=root.destroy,
              bg="#333355", fg="white", font=("Consolas", 10), relief="flat").pack(pady=8)

    root.mainloop()


def visualisasi_color(label_in, val_in, label_out, val_out, rgb_hex):
    root = tk.Tk()
    root.title("Visualisasi Color Space")
    root.configure(bg="#1e1e2e")
    root.resizable(False, False)

    tk.Label(root, text="Visualisasi Color Space",
             bg="#1e1e2e", fg="white", font=("Consolas", 13, "bold")).pack(pady=10)

    frame = tk.Frame(root, bg="#1e1e2e")
    frame.pack(padx=30, pady=10)

    tk.Label(frame, text="INPUT", bg="#1e1e2e", fg="#aaaaaa", font=("Consolas", 10)).grid(row=0, column=0)
    tk.Label(frame, text=label_in, bg="#1e1e2e", fg="white", font=("Consolas", 14, "bold")).grid(row=1, column=0)
    tk.Canvas(frame, width=160, height=160, bg=rgb_hex,
              highlightthickness=3, highlightbackground="#555577").grid(row=2, column=0, padx=15, pady=10)
    tk.Label(frame, text=val_in, bg="#1e1e2e", fg="#cccccc", font=("Consolas", 11)).grid(row=3, column=0)

    tk.Label(frame, text="→", bg="#1e1e2e", fg="white", font=("Consolas", 28)).grid(row=2, column=1, padx=10)

    tk.Label(frame, text="OUTPUT", bg="#1e1e2e", fg="#aaaaaa", font=("Consolas", 10)).grid(row=0, column=2)
    tk.Label(frame, text=label_out, bg="#1e1e2e", fg="white", font=("Consolas", 14, "bold")).grid(row=1, column=2)
    tk.Canvas(frame, width=160, height=160, bg=rgb_hex,
              highlightthickness=3, highlightbackground="#4477ff").grid(row=2, column=2, padx=15, pady=10)
    tk.Label(frame, text=val_out, bg="#1e1e2e", fg="#cccccc", font=("Consolas", 11)).grid(row=3, column=2)

    tk.Label(root, text=f"HEX: {rgb_hex.upper()}",
             bg="#1e1e2e", fg="#888888", font=("Consolas", 9)).pack(pady=3)

    tk.Button(root, text="  Tutup  ", command=root.destroy,
              bg="#333355", fg="white", font=("Consolas", 10), relief="flat").pack(pady=10)

    root.mainloop()


def visualisasi_transformasi(titik_awal, titik_hasil, judul):
    root = tk.Tk()
    root.title(f"Visualisasi {judul}")
    root.configure(bg="#1e1e2e")
    root.resizable(False, False)

    W, H = 520, 580

    tk.Label(root, text=f"Visualisasi {judul}",
             bg="#1e1e2e", fg="white", font=("Consolas", 13, "bold")).pack(pady=(10, 2))

    canvas = tk.Canvas(root, width=W, height=H - 100, bg="#12121e", highlightthickness=0)
    canvas.pack(padx=10, pady=5)

    all_x = [p[0] for p in titik_awal + titik_hasil]
    all_y = [p[1] for p in titik_awal + titik_hasil]

    if max(all_x) == min(all_x):
        all_x = [min(all_x) - 1, max(all_x) + 1]
    if max(all_y) == min(all_y):
        all_y = [min(all_y) - 1, max(all_y) + 1]

    pad = 55
    mn_x, mx_x = min(all_x) - 2, max(all_x) + 2
    mn_y, mx_y = min(all_y) - 2, max(all_y) + 2
    rx = mx_x - mn_x
    ry = mx_y - mn_y
    cw = W - 2 * pad
    ch = H - 100 - 2 * pad

    def to_c(x, y):
        cx = pad + (x - mn_x) / rx * cw
        cy = (H - 100 - pad) - (y - mn_y) / ry * ch
        return cx, cy

    if mn_x <= 0 <= mx_x:
        x1c, y1c = to_c(0, mn_y)
        x2c, y2c = to_c(0, mx_y)
        canvas.create_line(x1c, y1c, x2c, y2c, fill="#444466", width=1, dash=(4, 4))

    if mn_y <= 0 <= mx_y:
        x1c, y1c = to_c(mn_x, 0)
        x2c, y2c = to_c(mx_x, 0)
        canvas.create_line(x1c, y1c, x2c, y2c, fill="#444466", width=1, dash=(4, 4))

    if len(titik_awal) > 1:
        pts = [to_c(x, y) for x, y in titik_awal]
        for i in range(len(pts)):
            x1c, y1c = pts[i]
            x2c, y2c = pts[(i + 1) % len(pts)]
            canvas.create_line(x1c, y1c, x2c, y2c, fill="#555566", width=1, dash=(4, 3))

    if len(titik_hasil) > 1:
        pts = [to_c(x, y) for x, y in titik_hasil]
        for i in range(len(pts)):
            x1c, y1c = pts[i]
            x2c, y2c = pts[(i + 1) % len(pts)]
            canvas.create_line(x1c, y1c, x2c, y2c, fill="#4477ff", width=2)

    for i, (x, y) in enumerate(titik_awal):
        cx, cy = to_c(x, y)
        canvas.create_oval(cx - 5, cy - 5, cx + 5, cy + 5, fill="#666666", outline="#888888", width=2)
        canvas.create_text(cx + 14, cy - 10,
                           text=f"P{i + 1}({round(x, 1)},{round(y, 1)})",
                           fill="#888888", font=("Consolas", 8), anchor="w")

    for i, (x, y) in enumerate(titik_hasil):
        cx, cy = to_c(x, y)
        canvas.create_oval(cx - 5, cy - 5, cx + 5, cy + 5, fill="#4477ff", outline="#88aaff", width=2)
        canvas.create_text(cx + 14, cy + 10,
                           text=f"P{i + 1}'({round(x, 1)},{round(y, 1)})",
                           fill="#88aaff", font=("Consolas", 8), anchor="w")

    info = tk.Frame(root, bg="#1e1e2e")
    info.pack(pady=2)
    tk.Label(info, text="● Titik Asal  ", bg="#1e1e2e", fg="#666666", font=("Consolas", 9)).pack(side="left")
    tk.Label(info, text="● Titik Hasil", bg="#1e1e2e", fg="#4477ff", font=("Consolas", 9)).pack(side="left")

    tk.Button(root, text="  Tutup  ", command=root.destroy,
              bg="#333355", fg="white", font=("Consolas", 10), relief="flat").pack(pady=8)

    root.mainloop()