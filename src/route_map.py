"""Peta rute angkot hasil optimasi algoritma genetika."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from graph_builder import load_data, distance_matrix
from genetic_algorithm import solve_ga

ROOT = Path(__file__).resolve().parents[1]


def plot_route(stops, order, out=ROOT / "rute_angkot.png"):
    fig, ax = plt.subplots(figsize=(9, 7))
    closed = order + [order[0]]
    ax.plot(stops.loc[closed, "lon"], stops.loc[closed, "lat"], "-o", color="#1565c0", lw=2.2, ms=7, zorder=2)
    for k, i in enumerate(order):
        ax.annotate(f"{k+1}. {stops.loc[i, 'name']}", (stops.loc[i, "lon"], stops.loc[i, "lat"]),
                    textcoords="offset points", xytext=(6, 5), fontsize=8)
    ax.set_title("Rute optimal angkot (algoritma genetika)")
    ax.set_xlabel("Longitude"); ax.set_ylabel("Latitude"); ax.grid(alpha=0.3)
    fig.tight_layout(); fig.savefig(out, dpi=120); plt.close(fig)
    return out


if __name__ == "__main__":
    stops, od = load_data()
    res = solve_ga(distance_matrix(stops), generations=100)
    print("jarak (km):", round(res["distance_km"], 2))
    print("urutan halte:", " -> ".join(stops.loc[i, "name"] for i in res["order"]))
    print("peta:", plot_route(stops, res["order"]))
