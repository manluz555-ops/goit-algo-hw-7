import matplotlib.pyplot as plt
import networkx as nx


G = nx.Graph()
G.add_nodes_from(["Bottom", "Middle", "Top"])
G.add_edges_from([("Bottom", "Middle"), ("Middle", "Top")])


pos = {
    "Bottom": (0, 0),
    "Middle": (0, 1),
    "Top": (0, 2)
}

node_sizes = [6000, 3600, 1800]

plt.figure(figsize=(8, 9))
nx.draw_networkx_nodes(G, pos, node_size=node_sizes, node_color="lightblue", edgecolors="black")
nx.draw_networkx_edges(G, pos, width=2)

plt.plot(-0.3, 2.2, 'ko')
plt.plot(0.3, 2.2, 'ko')
plt.plot(0, 1.8, 'ko')
nose_x = [0, 0.4, 0]
nose_y = [2.1, 2.05, 2.0]

plt.plot([-0.7, -1.5], [1, 1.2], 'k-', linewidth=2)
plt.plot([-0.7, -1.8], [1, 1.0], 'k-', linewidth=2)
plt.plot([-0.7, -1.5], [1, 0.8], 'k-', linewidth=2)

plt.plot([0.7, 1.5], [1, 1.2], 'k-', linewidth=2)
plt.plot([0.7, 1.8], [1, 1.0], 'k-', linewidth=2)
plt.plot([0.7, 1.5], [1, 0.8], 'k-', linewidth=2)


hat_x = [-0.6, 0.6, 0]
hat_y = [2.3, 2.3, 3.2]
plt.fill(hat_x, hat_y, color='darkred')

scarf_x = [-0.8, 0.8, 0.8, -0.8]
scarf_y = [0.9, 0.9, 1.1, 1.1]
plt.fill(scarf_x, scarf_y, color='red')

plt.plot([0.2, 0.2], [0.9, 0.5], color='red', linewidth=6)
plt.plot([0.35, 0.35], [0.9, 0.6], color='red', linewidth=6)


plt.text(1.5, 1.5, "HAPPY\nNEW\nYEAR", fontsize=22, color='darkred', fontweight='bold')

plt.axis('off')
plt.title("Snowman Graph", fontsize=16)
plt.show()



