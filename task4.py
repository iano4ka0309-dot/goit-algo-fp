import uuid
import networkx as nx
import matplotlib.pyplot as plt
import heapq

class Node:
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())

def build_heap_tree(heap, i=0):
    if i >= len(heap):
        return None
    node = Node(heap[i])
    node.left = build_heap_tree(heap, 2*i+1)
    node.right = build_heap_tree(heap, 2*i+2)
    return node

def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node:
        graph.add_node(node.id, color=node.color, label=node.val)
        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1/2**layer
            pos[node.left.id] = (l, y-1)
            add_edges(graph, node.left, pos, x=l, y=y-1, layer=layer+1)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1/2**layer
            pos[node.right.id] = (r, y-1)
            add_edges(graph, node.right, pos, x=r, y=y-1, layer=layer+1)

def draw_heap(heap):
    root = build_heap_tree(heap)
    tree = nx.DiGraph()
    pos = {root.id: (0, 0)}
    add_edges(tree, root, pos)
    colors = [n[1]['color'] for n in tree.nodes(data=True)]
    labels = {n[0]: n[1]['label'] for n in tree.nodes(data=True)}
    plt.figure(figsize=(8, 5))
    nx.draw(tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors)
    plt.show()

heap = [1, 3, 5, 7, 9, 2, 4]
heapq.heapify(heap)
draw_heap(heap)
