import tkinter as tk
import math
import heapq

# ---------------- WINDOW ----------------
root = tk.Tk()
root.title("Smart Route Finder")
root.geometry("900x600")

# ---------------- INPUT ----------------
top = tk.Frame(root)
top.pack(pady=10)

tk.Label(top, text="Number of Cities:").grid(row=0, column=0)
city_entry = tk.Entry(top, width=5)
city_entry.grid(row=0, column=1)

tk.Label(top, text="Source:").grid(row=0, column=2)
src_entry = tk.Entry(top, width=5)
src_entry.grid(row=0, column=3)

tk.Label(top, text="Destination:").grid(row=0, column=4)
dest_entry = tk.Entry(top, width=5)
dest_entry.grid(row=0, column=5)

matrix_text = tk.Text(root, height=6, width=50)
matrix_text.pack()

tk.Label(root, text="Enter distance matrix (space separated)").pack()

canvas = tk.Canvas(root, width=600, height=400, bg="white")
canvas.pack(pady=20)

output = tk.Label(root, text="", font=("Arial", 12))
output.pack()

# ---------------- DRAW CITIES ----------------
def draw_cities(n):
    canvas.delete("all")
    coords = []
    cx, cy = 300, 200
    r = 150

    for i in range(n):
        angle = 2 * math.pi * i / n
        x = cx + r * math.cos(angle)
        y = cy + r * math.sin(angle)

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

# ---------------- DIJKSTRA ----------------
def dijkstra(matrix, start, end):
    n = len(matrix)
    dist = [float("inf")] * n
    prev = [-1] * n

    dist[start] = 0
    pq = [(0, start)]

    while pq:
        d, u = heapq.heappop(pq)

        for v in range(n):
            if matrix[u][v] > 0:
                new_dist = dist[u] + matrix[u][v]
                if new_dist < dist[v]:
                    dist[v] = new_dist
                    prev[v] = u
                    heapq.heappush(pq, (new_dist, v))

    # build path
    path = []
    curr = end
    while curr != -1:
        path.append(curr)
        curr = prev[curr]

    path.reverse()
    return path, dist[end]

# ---------------- BFS ----------------
def bfs(matrix, start):
    visited = []
    queue = [start]

    while queue:
        node = queue.pop(0)
        if node not in visited:
            visited.append(node)
            for i in range(len(matrix)):
                if matrix[node][i] > 0:
                    queue.append(i)

    return visited

# ---------------- MAIN FUNCTION ----------------
def solve():
    try:
        n = int(city_entry.get())
        start = int(src_entry.get())
        end = int(dest_entry.get())

        data = matrix_text.get("1.0", tk.END).strip().split("\n")
        matrix = [list(map(int, row.split())) for row in data]

        if len(matrix) != n:
            output.config(text="Matrix size error!")
            return

        coords = draw_cities(n)

        # Dijkstra
        path, cost = dijkstra(matrix, start, end)
        draw_path(coords, path)

        # BFS
        traversal = bfs(matrix, start)

        output.config(
            text=f"Shortest Path: {path} | Cost: {cost} \nBFS Traversal: {traversal}"
        )

    except Exception as e:
        output.config(text=f"Error: {e}")

# ---------------- BUTTON ----------------
tk.Button(root, text="Find Route", command=solve).pack(pady=10)

# ---------------- RUN ----------------
root.mainloop()