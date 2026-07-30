import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt

if "G" not in st.session_state:
    st.session_state.G = nx.Graph()
    st.session_state.node_types = {}

G = st.session_state.G
node_types = st.session_state.node_types

st.title("🌐 Interactive Network Simulator")

st.header("Add Node")

col1, col2 = st.columns(2)

with col1:
    node_name = st.text_input("Node Name")

with col2:
    node_type = st.selectbox("Node Type", ["PC", "Router"])

if st.button("Add Node"):
    if node_name:
        G.add_node(node_name)
        node_types[node_name] = node_type
        st.success(f"Added {node_name} ({node_type})")
    else:
        st.error("Enter node name")

st.header("Connect Nodes")

nodes = list(G.nodes)

if len(nodes) >= 2:
    col3, col4, col5 = st.columns(3)

    with col3:
        n1 = st.selectbox("Node 1", nodes, key="n1")

    with col4:
        n2 = st.selectbox("Node 2", nodes, key="n2")

    with col5:
        weight = st.number_input("Weight", min_value=1, value=1)

    if st.button("Connect"):
        G.add_edge(n1, n2, weight=weight)
        st.success(f"Connected {n1} - {n2}")
else:
    st.info("Add at least 2 nodes first")

def draw_graph(path=None):
    plt.clf()
    pos = nx.spring_layout(G)

    colors = ["orange" if node_types.get(n) == "Router" else "lightblue" for n in G.nodes]

    nx.draw(G, pos, with_labels=True, node_color=colors, node_size=2000)

    weights = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=weights)

    if path:
        edges = list(zip(path, path[1:]))
        nx.draw_networkx_edges(G, pos, edgelist=edges, edge_color='red', width=3)

st.header("Network Graph")

if st.button("Show Graph"):
    draw_graph()
    st.pyplot(plt)

st.header("Send Packet")

if len(nodes) >= 2:
    col6, col7 = st.columns(2)

    with col6:
        source = st.selectbox("Source", nodes, key="src")

    with col7:
        dest = st.selectbox("Destination", nodes, key="dst")

    if st.button("Find Path"):
        try:
            path = nx.dijkstra_path(G, source, dest)
            cost = nx.dijkstra_path_length(G, source, dest)

            st.success(f"Path: {' → '.join(path)} | Cost: {cost}")

            draw_graph(path)
            st.pyplot(plt)

        except:
            st.error("Path not found")
else:
    st.info("Add nodes first")