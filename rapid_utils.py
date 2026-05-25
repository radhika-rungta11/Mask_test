import numpy as np

def extract_edges(vertices, faces):
    edges = set()

    for face in faces:
        for i in range(len(face)):
            a = face[i]
            b = face[(i + 1) % len(face)]
            edges.add(tuple(sorted((a, b))))

    edge_list = []
    for e in edges:
        edge_list.append((vertices[e[0]], vertices[e[1]]))

    return edge_list