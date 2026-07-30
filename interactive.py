
import tkinter as tk
from tkinter import ttk
import time

# ---------------- WINDOW ----------------
root = tk.Tk()
root.title("Algorithm Visualizer")
root.geometry("900x600")

algo = tk.StringVar()
speed = tk.DoubleVar(value=0.5)

# ---------------- INPUT ----------------
top = tk.Frame(root)
top.pack(pady=10)

tk.Label(top, text="Numbers (e.g. 5,3,8,1):").grid(row=0, column=0)
entry = tk.Entry(top, width=25)
entry.grid(row=0, column=1)

tk.Label(top, text="Target:").grid(row=0, column=2)
target_entry = tk.Entry(top, width=10)
target_entry.grid(row=0, column=3)

dropdown = ttk.Combobox(top, textvariable=algo)
dropdown['values'] = ("Binary Search", "Merge Sort", "Quick Sort", "BFS", "DFS")
dropdown.grid(row=0, column=4, padx=10)

# ---------------- SPEED ----------------
tk.Label(root, text="Speed").pack()
tk.Scale(root, from_=0.1, to=1.0, resolution=0.1,
         orient=tk.HORIZONTAL, variable=speed).pack()

# ---------------- CANVAS ----------------
canvas = tk.Canvas(root, width=800, height=300, bg="white")
canvas.pack(pady=20)

output = tk.Label(root, text="", font=("Arial", 12))
output.pack()

info = tk.Label(root, text="", fg="blue")
info.pack()

# ---------------- DRAW ----------------
def draw(arr, colors=None):
    canvas.delete("all")
    w = 800
    h = 300
    bar_w = w / len(arr)

    for i, val in enumerate(arr):
        x0 = i * bar_w
        y0 = h - val * 5
        x1 = (i+1) * bar_w
        y1 = h
        color = colors[i] if colors else "blue"

        canvas.create_rectangle(x0, y0, x1, y1, fill=color)
        canvas.create_text(x0+5, y0, text=val, anchor=tk.SW)

    root.update()
    time.sleep(speed.get())

# ---------------- SORTING ----------------
def merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr)//2
        L = arr[:mid]
        R = arr[mid:]

        merge_sort(L)
        merge_sort(R)

        i = j = k = 0

        while i < len(L) and j < len(R):
            draw(arr, ["yellow"]*len(arr))
            if L[i] < R[j]:
                arr[k] = L[i]
                i += 1
            else:
                arr[k] = R[j]
                j += 1
            k += 1

        while i < len(L):
            arr[k] = L[i]
            i += 1
            k += 1

        while j < len(R):
            arr[k] = R[j]
            j += 1
            k += 1

def quick_sort(arr, low, high):
    if low < high:
        p = partition(arr, low, high)
        quick_sort(arr, low, p-1)
        quick_sort(arr, p+1, high)

def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1

    for j in range(low, high):
        colors = ["red" if x == j else "blue" for x in range(len(arr))]
        draw(arr, colors)

        if arr[j] < pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i+1], arr[high] = arr[high], arr[i+1]
    return i+1

# ---------------- SEARCH ----------------
def binary_search(arr, target):
    left, right = 0, len(arr)-1

    while left <= right:
        mid = (left + right)//2
        colors = ["blue"]*len(arr)
        colors[mid] = "red"
        draw(arr, colors)

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1

# ---------------- GRAPH ----------------
def bfs():
    graph = {0:[1,2], 1:[3], 2:[4], 3:[], 4:[]}
    visited = []
    queue = [0]

    while queue:
        node = queue.pop(0)
        if node not in visited:
            visited.append(node)
            output.config(text=f"BFS: {visited}")
            root.update()
            time.sleep(speed.get())
            queue += graph[node]

def dfs(node, visited, graph):
    visited.append(node)
    output.config(text=f"DFS: {visited}")
    root.update()
    time.sleep(speed.get())

    for n in graph[node]:
        if n not in visited:
            dfs(n, visited, graph)

# ---------------- START ----------------
def start():
    choice = algo.get()

    if choice in ["Merge Sort", "Quick Sort", "Binary Search"]:
        try:
            arr = list(map(int, entry.get().split(',')))
        except:
            output.config(text="Invalid Input!")
            return

    if choice == "Merge Sort":
        info.config(text="Time: O(n log n)")
        merge_sort(arr)
        draw(arr, ["green"]*len(arr))
        output.config(text="Merge Sort Done")

    elif choice == "Quick Sort":
        info.config(text="Time: O(n log n)")
        quick_sort(arr, 0, len(arr)-1)
        draw(arr, ["green"]*len(arr))
        output.config(text="Quick Sort Done")

    elif choice == "Binary Search":
        info.config(text="Time: O(log n)")
        arr.sort()
        target = int(target_entry.get())
        result = binary_search(arr, target)

        if result != -1:
            output.config(text=f"Found at index {result}")
        else:
            output.config(text="Not Found")

    elif choice == "BFS":
        info.config(text="Graph Traversal")
        bfs()

    elif choice == "DFS":
        info.config(text="Graph Traversal")
        graph = {0:[1,2],1:[3],2:[4],3:[],4:[]}
        dfs(0, [], graph)

# ---------------- BUTTONS ----------------
btn = tk.Frame(root)
btn.pack()

tk.Button(btn, text="Start", command=start).grid(row=0, column=0, padx=10)

def clear():
    canvas.delete("all")
    output.config(text="")
    info.config(text="")

tk.Button(btn, text="Clear", command=clear).grid(row=0, column=1)

# ---------------- RUN ----------------
root.mainloop()