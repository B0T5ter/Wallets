import tkinter as tk

root = tk.Tk()
root.title("Pionowe framy + dolny frame")
root.geometry("1500x800")

# Kolory
top_colors = ["#44709c", "#5887b7", "#8aa1b9", "#aac3dd", "#7ca3cb"]
bottom_color = "#8aa1b9"
bg_color = "#7ca3cb"

root.configure(bg=bg_color)

# Funkcja do rysowania prostokąta z zaokrąglonymi rogami
def round_rectangle(canvas, x1, y1, x2, y2, radius=25, **kwargs):
    points = [
        x1+radius, y1,
        x2-radius, y1,
        x2, y1,
        x2, y1+radius,
        x2, y2-radius,
        x2, y2,
        x2-radius, y2,
        x1+radius, y2,
        x1, y2,
        x1, y2-radius,
        x1, y1+radius,
        x1, y1
    ]
    return canvas.create_polygon(points, smooth=True, **kwargs)

# Canvas główny
canvas = tk.Canvas(root, bg=bg_color, highlightthickness=0)
canvas.pack(fill="both", expand=True)

# Wysokość i spacing
top_height = 100
spacing = 10

# Tworzymy każdy frame osobno
round_rectangle(canvas, 20, spacing, 1480, spacing+top_height, radius=20, fill=top_colors[0], outline="")
round_rectangle(canvas, 20, 2*(spacing+top_height), 1480, 2*(spacing+top_height)+top_height, radius=20, fill=top_colors[1], outline="")
round_rectangle(canvas, 20, 3*(spacing+top_height), 1480, 3*(spacing+top_height)+top_height, radius=20, fill=top_colors[2], outline="")
round_rectangle(canvas, 20, 4*(spacing+top_height), 1480, 4*(spacing+top_height)+top_height, radius=20, fill=top_colors[3], outline="")
round_rectangle(canvas, 20, 5*(spacing+top_height), 1480, 5*(spacing+top_height)+top_height, radius=20, fill=top_colors[4], outline="")

# Dolny frame
canvas.create_rectangle(0, 6*(top_height+spacing), 1500, 800, fill=bottom_color, outline="")

root.mainloop()
