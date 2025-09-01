import heapq
import itertools

#data kota: waktu tempuh dan tingkat kemacetan
cities = {
    "Kota A": {"waktu": 3, "macet": 4},
    "Kota B": {"waktu": 5, "macet": 6},
    "Kota C": {"waktu": 2, "macet": 8},
    "Kota D": {"waktu": 4, "macet": 3},
}

# Fungsi biaya (semakin rendah semakin baik)
def city_cost(city):
    data = cities[city]
    return data["waktu"] + (data["macet"] / 2)

# Heuristik: total biaya sisa
def heuristic(path):
    remaining = [c for c in cities if c not in path]
    return sum(city_cost(c) for c in remaining)

# Best First Search
def best_first_delivery(max_cost=26, max_citys=3):
    queue = []
    counter = itertools.count()
    heapq.heappush(queue, (0, next(counter), [], 0))   # (heuristik, id, path, cost_so_far)

    while queue:
        h, _, path, cost = heapq.heappop(queue)

        if len(path) == max_citys or len(path) == len(cities):
            if cost <= max_cost:
                return path, cost
            #return path, cost

        for city in cities:
            if city not in path:
                new_path = path + [city]
                new_cost = cost + city_cost(city)
                h_val = new_cost + heuristic(new_path)
                heapq.heappush(queue, (h_val, next(counter), new_path, new_cost))

# Depth First Search dengan batas waktu dan kota
def dfs_delivery_limited(max_cost=26, max_cities=3):
    stack = [([], 0)]  # (path, total_cost)
    best_path = []
    best_cost = float('inf')
    #harus hapal
    while stack:
        path, cost = stack.pop()

        # Jika jumlah kota sudah mencapai batas
        # harus hapal
        if len(path) == max_cities or len(path) == len(cities):
            if cost <= max_cost and cost < best_cost:
                best_path = path
                best_cost = cost
            continue

        for city in cities:
            if city not in path:
                new_path = path + [city]
                new_cost = cost + city_cost(city)
                #harus hapal
                if new_cost <= max_cost and len(new_path) <= max_cities:
                    stack.append((new_path, new_cost))

    return best_path, best_cost if best_path else ([], 0)

# Depth First Search tanpa batas waktu dan kota
def dfs_delivery_no_limit():
    stack = [([], 0)]  # (path, total_cost)
    best_path = []
    best_cost = float('inf')

    while stack:
        path, cost = stack.pop()

        # Jika semua kota sudah dikunjungi
        if len(path) == len(cities):
            if cost < best_cost:
                best_path = path
                best_cost = cost
            continue

        for city in cities:
            if city not in path:
                new_path = path + [city]
                new_cost = cost + city_cost(city)
                stack.append((new_path, new_cost))

    return best_path, best_cost if best_path else ([], 0)

# Jalankan pencarian
#result_path, total_cost = best_first_delivery()

#result_path, total_cost = dfs_delivery_limited()

result_path, total_cost = dfs_delivery_no_limit()

# Tampilkan hasil
print("Urutan Pengiriman Optimal:")
for i, city in enumerate(result_path, 1):
    print(f"{i}. {city} (Biaya: {city_cost(city)})")

print(f"\nTotal Biaya Perjalanan: {round(total_cost, 2)}")
