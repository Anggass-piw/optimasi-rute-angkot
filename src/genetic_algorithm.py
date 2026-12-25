"""Algoritma genetika untuk rute angkot (TSP) dengan order crossover dan mutasi swap."""
import numpy as np
from graph_builder import load_data, distance_matrix


def route_distance(order, D):
    return float(sum(D[order[i], order[(i + 1) % len(order)]] for i in range(len(order))))


def order_crossover(p1, p2, rng):
    n = len(p1)
    a, b = sorted(rng.choice(np.arange(1, n), size=2, replace=False))
    child = [None] * n
    child[a:b] = p1[a:b]
    fill = [g for g in p2 if g not in child]
    k = 0
    for i in range(n):
        if child[i] is None:
            child[i] = fill[k]; k += 1
    return child


def mutate(order, rng, rate=0.25):
    if rng.random() < rate:
        i, j = rng.choice(len(order), size=2, replace=False)
        order[i], order[j] = order[j], order[i]
    return order


def solve_ga(D, pop_size=60, generations=80, seed=42, elite=2):
    rng = np.random.default_rng(seed)
    n = D.shape[0]
    pop = [rng.permutation(n).tolist() for _ in range(pop_size)]
    history = []
    for _ in range(generations):
        pop.sort(key=lambda o: route_distance(o, D))
        history.append(route_distance(pop[0], D))
        new_pop = pop[:elite]
        while len(new_pop) < pop_size:
            a, b = rng.choice(pop_size, size=2, replace=False)[:2]
            p1 = pop[min(a, b, key=lambda i: route_distance(pop[i], D))]
            p2 = pop[max(a, b, key=lambda i: route_distance(pop[i], D))]
            child = mutate(order_crossover(p1, p2, rng), rng)
            new_pop.append(child)
        pop = new_pop
    best = min(pop, key=lambda o: route_distance(o, D))
    return {"order": best, "distance_km": route_distance(best, D), "history": history}


def demand_coverage(order, od, stops):
    pos = {stops.loc[i, "stop_id"]: k for k, i in enumerate(order)}
    served = 0.0
    for _, r in od.iterrows():
        o, d = r["origin"], r["destination"]
        if o in pos and d in pos and pos[o] != pos[d]:
            served += r["demand"]
    return served


if __name__ == "__main__":
    stops, od = load_data()
    D = distance_matrix(stops)
    res = solve_ga(D)
    print("jarak terbaik (km):", round(res["distance_km"], 2))
    print("rute:", " -> ".join(stops.loc[i, "name"] for i in res["order"]))
