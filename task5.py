import uuid
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

class Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key
        self.id = str(uuid.uuid4())

def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node:
        graph.add_node(node.id, label=node.val)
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

def get_colors(n):
    return [f'#{int(255-i*(200/n)):02x}{int(100+i*(155/n)):02x}ff' for i in range(n)]

def dfs(root):
    stack = [root]
    order = []
    while stack:
        node = stack.pop()
        if node:
            order.append(node.id)
            stack.append(node.right)
            stack.append(node.left)
    return order

def bfs(root):
    queue = deque([root])
    order = []
    while queue:
        node = queue.popleft()
        if node:
            order.append(node.id)
            queue.append(node.left)
            queue.append(node.right)
    return order

def draw_traversal(root, order, title):
    tree = nx.DiGraph()
    pos = {root.id: (0, 0)}
    add_edges(tree, root, pos)
    colors_map = {nid: col for nid, col in zip(order, get_colors(len(order)))}
    colors = [colors_map.get(n, '#ffffff') for n in tree.nodes()]
    labels = {n[0]: n[1]['label'] for n in tree.nodes(data=True)}
    plt.figure(figsize=(8, 5))
    plt.title(title)
    nx.draw(tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors)
    plt.show()

root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)

draw_traversal(root, dfs(root), "DFS")
draw_traversal(root, bfs(root), "BFS")
