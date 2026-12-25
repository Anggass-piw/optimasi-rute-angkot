"""Membangun graf lengkap antar-halte angkot dari koordinat dan matriks OD."""
from pathlib import Path
import math
import networkx as nx
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def haversine(lat1, lon1, lat2, lon2):
    r = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    a = math.sin((p2 - p1) / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(math.radians(lon2 - lon1) / 2) ** 2
    return 2 * r * math.asin(math.sqrt(a))


def load_data():
    stops = pd.read_csv(ROOT / "data/stops.csv")
    od = pd.read_csv(ROOT / "data/od_matrix.csv")
    return stops, od


def distance_matrix(stops):
    lat, lon = stops["lat"].to_numpy(), stops["lon"].to_numpy()
    n = len(stops)
    D = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            D[i, j] = haversine(lat[i], lon[i], lat[j], lon[j])
    return D


def build_graph(stops):
    D = distance_matrix(stops)
    G = nx.Graph()
    for i, row in stops.iterrows():
        G.add_node(i, name=row["name"], lat=row["lat"], lon=row["lon"])
    for i in range(len(stops)):
        for j in range(i + 1, len(stops)):
            G.add_edge(i, j, weight=round(float(D[i, j]), 3))
    return G


if __name__ == "__main__":
    stops, od = load_data()
    G = build_graph(stops)
    print("halte:", G.number_of_nodes(), "| edge:", G.number_of_edges(), "| total OD:", len(od))
