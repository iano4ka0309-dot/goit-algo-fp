items = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350}
}

def greedy_algorithm(items, budget):
    sorted_items = sorted(items.items(), key=lambda x: x[1]['calories']/x[1]['cost'], reverse=True)
    result = []
    total_cost = 0
    for name, data in sorted_items:
        if total_cost + data['cost'] <= budget:
            result.append(name)
            total_cost += data['cost']
    return result

def dynamic_programming(items, budget):
    names = list(items.keys())
    costs = [items[n]['cost'] for n in names]
    cals = [items[n]['calories'] for n in names]
    n = len(names)
    dp = [[0]*(budget+1) for _ in range(n+1)]
    for i in range(1, n+1):
        for w in range(budget+1):
            dp[i][w] = dp[i-1][w]
            if costs[i-1] <= w:
                dp[i][w] = max(dp[i][w], dp[i-1][w-costs[i-1]] + cals[i-1])
    result = []
    w = budget
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i-1][w]:
            result.append(names[i-1])
            w -= costs[i-1]
    return result

print("Жадібний:", greedy_algorithm(items, 100))
print("Динамічне:", dynamic_programming(items, 100))
