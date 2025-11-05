def solve_knapsack():
    values = [50, 100, 150, 200]
    weights = [8, 16, 32, 40]
    capacity = 64
    n = len(values) - 1

    def knapsack(W, i):
        if i < 0 or W <= 0:
            return 0
        if weights[i] > W:
            return knapsack(W, i - 1)
        include = values[i] + knapsack(W - weights[i], i - 1)
        exclude = knapsack(W, i - 1)
        return max(include, exclude)

    max_value = knapsack(capacity, n)
    print(f"Maximum value in Knapsack = {max_value}")

if __name__ == "__main__":
    solve_knapsack()
