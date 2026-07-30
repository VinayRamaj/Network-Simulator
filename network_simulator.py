import tkinter as tk
from tkinter import simpledialog, messagebox
import networkx as nx
import matplotlib.pyplot as plt
import threading
import time

G = nx.Graph()
node_types = {}

root = tk.Tk()
root.title("Advanced Network Simulator")
root.geometry("400x400")

status = tk.StringVar()
status.set("Welcome to Network Simulator")

def add_node():
    node = simpledialog.askstring("Input", "Enter Node Name:")
    ntype = simpledialog.askstring("Input", "Type (PC/Router):")

    if node:
        G.add_node(node)
        node_types[node] = ntype if ntype else "PC"
        status.set(f"Added {node} ({node_types[node]})")

def add_edge():
    n1 = simpledialog.askstring("Input", "Enter First Node:")
    n2 = simpledialog.askstring("Input", "Enter Second Node:")
    weight = simpledialog.askinteger("Input", "Enter Distance:")

    if n1 in G.nodes and n2 in G.nodes:
        G.add_edge(n1, n2, weight=weight)
        status.set(f"Connected {n1} - {n2}")
    else:
        messagebox.showerror("Error", "Nodes must exist!")

def draw_graph(highlight_path=None):
    plt.clf()
    pos = nx.spring_layout(G)

    colors = []
    for node in G.nodes:
        if node_types.get(node) == "Router":
            colors.append("orange")
        else:
            colors.append("lightblue")

    nx.draw(G, pos, with_labels=True, node_color=colors, node_size=2000)

    weights = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=weights)

    if highlight_path:
        edges = list(zip(highlight_path, highlight_path[1:]))
        nx.draw_networkx_edges(G, pos, edgelist=edges, edge_color='red', width=3)
    return pos

def show_graph():
    draw_graph()
    plt.title("Network Topology")
    plt.show()

def animate_packet(path):
    pos = nx.spring_layout(G)

    for i in range(len(path) - 1):
        plt.clf()
        draw_graph(path)

        x1, y1 = pos[path[i]]
        x2, y2 = pos[path[i+1]]

        for t in range(20):
            xt = x1 + (x2 - x1) * t / 20
            yt = y1 + (y2 - y1) * t / 20

            plt.clf()
            draw_graph(path)
            plt.scatter(xt, yt, c='red', s=300)
            plt.pause(0.1)

    plt.show()

def send_packet():
    start = simpledialog.askstring("Input", "Source Node:")
    end = simpledialog.askstring("Input", "Destination Node:")

    try:
        path = nx.dijkstra_path(G, start, end)
        cost = nx.dijkstra_path_length(G, start, end)

        status.set(f"Sending packet: {' -> '.join(path)} | Cost: {cost}")

        threading.Thread(target=animate_packet, args=(path,)).start()

    except:
        messagebox.showerror("Error", "Path not found!")

tk.Label(root, text="Network Simulator", font=("Arial", 16)).pack(pady=10)

tk.Button(root, text="Add Node", width=25, command=add_node).pack(pady=5)
tk.Button(root, text="Connect Nodes", width=25, command=add_edge).pack(pady=5)
tk.Button(root, text="Show Network", width=25, command=show_graph).pack(pady=5)
tk.Button(root, text="Send Packet (Animated)", width=25, command=send_packet).pack(pady=5)

tk.Label(root, textvariable=status, wraplength=300, fg="blue").pack(pady=20)

root.mainloop()