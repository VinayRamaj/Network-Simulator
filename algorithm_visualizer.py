import tkinter as tk
from tkinter import ttk
import time

# -------------------- ALGORITHMS --------------------

# Binary Search
def binary_search(arr, target):
    steps = []
    left, right = 0, len(arr)-1

    while left <= right:
        mid = (left + right)//2
        steps.append((left, mid, right))

        if arr[mid] == target:
            return steps, mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return steps, -1

# Merge Sort
def merge_sort(arr):
    steps = []

    def merge_sort_recursive(a):
        if len(a) > 1:
            mid = len(a)//2
            L = a[:mid]
            R = a[mid:]

            merge_sort_recursive(L)
            merge_sort_recursive(R)

            i = j = k = 0

            while i < len(L) and j < len(R):
                if L[i] < R[j]:
                    a[k] = L[i]
                    i += 1
                else:
                    a[k] = R[j]
                    j += 1
                k += 1
                steps.append(a.copy())

            while i < len(L):
                a[k] = L[i]
                i += 1
                k += 1
                steps.append(a.copy())

            while j < len(R):
                a[k] = R[j]
                j += 1
                k += 1
                steps.append(a.copy())

    merge_sort_recursive(arr)
    return steps

# Quick Sort
def quick_sort(arr):
    steps = []

    def partition(a, low, high):
        pivot = a[high]
        i = low - 1
        for j in range(low, high):
            if a[j] < pivot:
                i += 1
                a[i], a[j] = a[j], a[i]
                steps.append(a.copy())
        a[i+1], a[high] = a[high], a[i+1]
        steps.append(a.copy())
        return i+1

    def quick_sort_recursive(a, low, high):
        if low < high:
            pi = partition(a, low, high)
            quick_sort_recursive(a, low, pi-1)
            quick_sort_recursive(a, pi+1, high)

    quick_sort_recursive(arr, 0, len(arr)-1)
    return steps

# BFS
def bfs(graph, start):
    visited = []
    queue = [start]
    order = []

    while queue:
        node = queue.pop(0)
        if node not in visited:
            visited.append(node)
            order.append(node)
            queue.extend(graph[node])

    return order

# DFS
def dfs(graph, start, visited=None, order=None):
    if visited is None:
        visited = []
        order = []

    visited.append(start)
    order.append(start)

    for neighbor in graph[start]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited, order)

    return order

# -------------------- GUI --------------------

root = tk.Tk()
root.title("Algorithm Visualizer")
root.geometry("800x500")

# Input
tk.Label(root, text="Enter Numbers (comma separated):").pack()
entry = tk.Entry(root, width=50)
entry.pack()

# Target (for binary search)
tk.Label(root, text="Enter Target (for Binary Search):").pack()
target_entry = tk.Entry(root)
target_entry.pack()

# Dropdown
algo_var = tk.StringVar()
dropdown = ttk.Combobox(root, textvariable=algo_var)
dropdown['values'] = ("Binary Search", "Merge Sort", "Quick Sort", "BFS", "DFS")
dropdown.pack()

# Canvas
canvas = tk.Canvas(root, width=700, height=200, bg="white")
canvas.pack(pady=20)

# Output label
output_label = tk.Label(root, text="")
output_label.pack()

# Draw bars
def draw_array(arr, color="blue"):
    canvas.delete("all")
    c_width = 700
    c_height = 200
    bar_width = c_width / len(arr)

    for i, val in enumerate(arr):
        x0 = i * bar_width
        y0 = c_height - val * 5
        x1 = (i+1) * bar_width
        y1 = c_height
        canvas.create_rectangle(x0, y0, x1, y1, fill=color)
        canvas.create_text(x0+10, y0, anchor=tk.SW, text=str(val))

    root.update()

# Start button
def start():
    algo = algo_var.get()

    if algo in ["Merge Sort", "Quick Sort", "Binary Search"]:
        arr = list(map(int, entry.get().split(',')))

    if algo == "Binary Search":
        arr.sort()
        target = int(target_entry.get())
        steps, result = binary_search(arr, target)

        for step in steps:
            draw_array(arr, "yellow")
            time.sleep(0.5)

        if result != -1:
            output_label.config(text=f"Found at index {result}")
        else:
            output_label.config(text="Not Found")

    elif algo == "Merge Sort":
        steps = merge_sort(arr)
        for step in steps:
            draw_array(step, "green")
            time.sleep(0.3)
        output_label.config(text="Merge Sort Completed")

    elif algo == "Quick Sort":
        steps = quick_sort(arr)
        for step in steps:
            draw_array(step, "red")
            time.sleep(0.3)
        output_label.config(text="Quick Sort Completed")

    elif algo == "BFS":
        graph = {0:[1,2],1:[3],2:[4],3:[],4:[]}
        result = bfs(graph, 0)
        output_label.config(text=f"BFS Traversal: {result}")

    elif algo == "DFS":
        graph = {0:[1,2],1:[3],2:[4],3:[],4:[]}
        result = dfs(graph, 0)
        output_label.config(text=f"DFS Traversal: {result}")

# Button
tk.Button(root, text="Start", command=start).pack()

root.mainloop()