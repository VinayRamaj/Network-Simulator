import tkinter as tk
import itertools
import math

# ---------------- WINDOW ----------------
root = tk.Tk()
root.title("TSP Visualizer")
root.geometry("900x600")

# ---------------- INPUT ----------------
top = tk.Frame(root)
top.pack(pady=10)

tk.Label(top, text="Number of Cities:").grid(row=0, column=0)
city_entry = tk.Entry(top, width=5)
city_entry.grid(row=0, column=1)

matrix_text = tk.Text(root, height=5, width=50)
matrix_text.pack()

tk.Label(root, text="Enter distance matrix (row-wise, space separated)").pack()

canvas = tk.Canvas(root, width=600, height=400, bg="white")
canvas.pack(pady=20)

output = tk.Label(root, text="", font=("Arial", 12))
output.pack()

# ---------------- DRAW CITIES ----------------
def draw_cities(n):
    canvas.delete("all")
    coords = []
    center_x, center_y = 300, 200
    radius = 150

    for i in range(n):
        angle = 2 * math.pi * i / n
        x = center_x + radius * math.cos(angle)
        y = center_y + radius * math.sin(angle)

        coords.append((x, y))
        canvas.create_oval(x-10, y-10, x+10, y+10, fill="blue")
        canvas.create_text(x, y-15, text=str(i))

    return coords

# ---------------- DRAW PATH ----------------
def draw_path(coords, path):
    for i in range(len(path)-1):
        x1, y1 = coords[path[i]]
        x2, y2 = coords[path[i+1]]
        canvas.create_line(x1, y1, x2, y2, fill="red", width=2)

# ---------------- TSP LOGIC ----------------
def solve_tsp():
    try:
        n = int(city_entry.get())
        data = matrix_text.get("1.0", tk.END).strip().split("\n")
        matrix = [list(map(int, row.split())) for row in data]

        coords = draw_cities(n)

        cities = list(range(n))
        min_cost = float("inf")
        best_path = []

        for perm in itertools.permutations(cities[1:]):
            path = [0] + list(perm) + [0]
            cost = 0

            for i in range(len(path)-1):
                cost += matrix[path[i]][path[i+1]]

            if cost < min_cost:
                min_cost = cost
                best_path = path

        draw_path(coords, best_path)

        output.config(text=f"Best Path: {best_path} | Cost: {min_cost}")

    except:
        output.config(text="Invalid Input!")

# ---------------- BUTTON ----------------
tk.Button(root, text="Solve TSP", command=solve_tsp).pack(pady=10)

# ---------------- RUN ----------------
root.mainloop()