from collections import defaultdict, deque


class EdmondsKarp:
    def __init__(self):
        self.graph = defaultdict(lambda: defaultdict(int))
        self.nodes = set()

    def add_edge(self, u, v, capacity):
        self.graph[u][v] += capacity
        self.nodes.add(u)
        self.nodes.add(v)

    def bfs(self, source, sink, parent):
        visited = {source}
        queue = deque([source])
        while queue:
            u = queue.popleft()
            for v in self.graph[u]:
                if v not in visited and self.graph[u][v] > 0:
                    visited.add(v)
                    parent[v] = u
                    if v == sink:
                        return True
                    queue.append(v)
        return False

    def max_flow(self, source, sink):
        parent = {}
        max_flow_val = 0
        flow_on_edge = defaultdict(lambda: defaultdict(int))

        while self.bfs(source, sink, parent):
            path_flow = float('inf')
            s = sink
            while s != source:
                u = parent[s]
                path_flow = min(path_flow, self.graph[u][s])
                s = parent[s]

            v = sink
            while v != source:
                u = parent[v]
                self.graph[u][v] -= path_flow
                self.graph[v][u] += path_flow
                flow_on_edge[u][v] += path_flow
                v = parent[v]

            max_flow_val += path_flow
            parent = {}

        return max_flow_val, flow_on_edge


def build_logistics_network():
    ek = EdmondsKarp()

    # Terminals -> Warehouses
    edges = [
        ("Термінал 1", "Склад 1", 25),
        ("Термінал 1", "Склад 2", 20),
        ("Термінал 1", "Склад 3", 15),
        ("Термінал 2", "Склад 3", 15),
        ("Термінал 2", "Склад 4", 30),
        ("Термінал 2", "Склад 2", 10),
        # Warehouses -> Shops
        ("Склад 1", "Магазин 1", 15),
        ("Склад 1", "Магазин 2", 10),
        ("Склад 1", "Магазин 3", 20),
        ("Склад 2", "Магазин 4", 15),
        ("Склад 2", "Магазин 5", 10),
        ("Склад 2", "Магазин 6", 25),
        ("Склад 3", "Магазин 7", 20),
        ("Склад 3", "Магазин 8", 15),
        ("Склад 3", "Магазин 9", 10),
        ("Склад 4", "Магазин 10", 20),
        ("Склад 4", "Магазин 11", 10),
        ("Склад 4", "Магазин 12", 15),
        ("Склад 4", "Магазин 13", 5),
        ("Склад 4", "Магазин 14", 10),
    ]

    for u, v, cap in edges:
        ek.add_edge(u, v, cap)

    return ek


def solve():
    ek = build_logistics_network()

    ek.add_edge("ДЖЕРЕЛО", "Термінал 1", 10000)
    ek.add_edge("ДЖЕРЕЛО", "Термінал 2", 10000)

    for i in range(1, 15):
        ek.add_edge(f"Магазин {i}", "СТІК", 10000)

    total_flow, flow_on_edge = ek.max_flow("ДЖЕРЕЛО", "СТІК")
    return total_flow, flow_on_edge


def trace_terminal_to_shop_flows(flow_on_edge):
    terminals = ["Термінал 1", "Термінал 2"]
    warehouses = ["Склад 1", "Склад 2", "Склад 3", "Склад 4"]
    shops = [f"Магазин {i}" for i in range(1, 15)]

    warehouse_from_terminal = defaultdict(lambda: defaultdict(float))

    for t in terminals:
        for w in warehouses:
            warehouse_from_terminal[w][t] = flow_on_edge[t][w]

    warehouse_fraction = defaultdict(lambda: defaultdict(float))
    for w in warehouses:
        total_in = sum(warehouse_from_terminal[w][t] for t in terminals)
        if total_in > 0:
            for t in terminals:
                warehouse_fraction[w][t] = warehouse_from_terminal[w][t] / total_in

    results = defaultdict(lambda: defaultdict(float))
    for w in warehouses:
        for s in shops:
            shop_flow = flow_on_edge[w][s]
            if shop_flow > 0:
                for t in terminals:
                    results[t][s] += shop_flow * warehouse_fraction[w][t]

    return results


if __name__ == "__main__":
    total_flow, flow_on_edge = solve()

    print(f"{'='*60}")
    print(f"МАКСИМАЛЬНИЙ ПОТІК: {total_flow} одиниць")
    print(f"{'='*60}\n")

    print("ПОТОКИ МІЖ ТЕРМІНАЛАМИ І СКЛАДАМИ:")
    print(f"{'Від':<15} {'До':<15} {'Потік':>10}")
    print("-" * 45)
    for terminal in ["Термінал 1", "Термінал 2"]:
        for warehouse in ["Склад 1", "Склад 2", "Склад 3", "Склад 4"]:
            f = flow_on_edge[terminal][warehouse]
            if f > 0:
                print(f"{terminal:<15} {warehouse:<15} {f:>10}")

    print("\nПОТОКИ МІЖ СКЛАДАМИ І МАГАЗИНАМИ:")
    print(f"{'Від':<15} {'До':<15} {'Потік':>10}")
    print("-" * 45)
    for warehouse in ["Склад 1", "Склад 2", "Склад 3", "Склад 4"]:
        for i in range(1, 15):
            shop = f"Магазин {i}"
            f = flow_on_edge[warehouse][shop]
            if f > 0:
                print(f"{warehouse:<15} {shop:<15} {f:>10}")

    print("\n\nТАБЛИЦЯ РОЗПОДІЛУ ПОТОКІВ (ТЕРМІНАЛ → МАГАЗИН):")
    print(f"{'Термінал':<15} {'Магазин':<15} {'Фактичний Потік':>18}")
    print("-" * 50)

    terminal_shop = trace_terminal_to_shop_flows(flow_on_edge)
    grand_total = 0
    for t in ["Термінал 1", "Термінал 2"]:
        t_total = 0
        for i in range(1, 15):
            s = f"Магазин {i}"
            val = terminal_shop[t][s]
            if val > 0:
                print(f"{t:<15} {s:<15} {val:>18.1f}")
                t_total += val
        print(f"  Підсумок {t}: {t_total:.1f}")
        grand_total += t_total
        print()
    print(f"ЗАГАЛЬНИЙ ПОТІК: {grand_total:.1f}")

    print("\nПОТІК НА МАГАЗИН:")
    for i in range(1, 15):
        s = f"Магазин {i}"
        total_shop = flow_on_edge["Склад 1"][s] + flow_on_edge["Склад 2"][s] + \
                     flow_on_edge["Склад 3"][s] + flow_on_edge["Склад 4"][s]
        print(f"  {s}: {total_shop}")


# 1. Які термінали забезпечують найбільший потік?
# Термінал 1 (~60 од.) дещо більший за Термінал 2 (~55 од.) через ширшу сумарну
# пропускну здатність (60 vs 55 на виходах).
# 2. Маршрути з найменшою пропускною здатністю:
# Склад 4 → Магазин 13 (5 од.) і Склад 2 → Термінал 2 (10 од.) — вузькі місця, що обмежують розподіл.
# 3. Магазини з нульовим постачанням:
# Магазини 3, 9, 12, 13, 14 отримали 0 одиниць — їхнє постачання заблоковане насиченістю вхідних складів.
# Наприклад, Склад 1 повністю насичений Магазинами 1 і 2 (25/45 виходу), тому Магазин 3 не отримав нічого.
# Щоб виправити — збільшити ємність Склад 1 → Магазин 3 АБО додати альтернативний маршрут.
# 4. Вузькі місця:
# Виходи Складу 1 (45 можливих, але вхід лише 25) та Складу 2 (50 можливих, але вхід 30) є вузькими місцями.
# Збільшення пропускної здатності Термінал 1 → Склад 1 або додавання нових маршрутів до
# магазинів 3, 9, 12–14 дозволить підвищити загальний потік.
