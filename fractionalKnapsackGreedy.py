def fractional_knapsack(weights, values, capacity):
    items = [(w, v, v / w) for w, v in zip(weights, values)]
    items.sort(key=lambda x: x[2], reverse=True)

    total_value = 0.0
    for weight, value, ratio in items:
        if capacity == 0:
            break
        if weight <= capacity:
            total_value += value
            capacity -= weight
        else:
            total_value += capacity * ratio
            capacity = 0
    return total_value

if __name__ == "__main__":
    weights = [10, 20, 30]
    values = [60, 100, 120]
    capacity = 50

    max_value = fractional_knapsack(weights, values, capacity)
    print(f"Maximum value in Knapsack = {max_value}")
