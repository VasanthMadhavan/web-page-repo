def get_laptop_cost(laptops, budget):
    # Remove duplicates
    laptops = sorted(set(laptops))

    print(laptops)

    if laptops[-2] <= budget:
        return laptops[-2]

    # Otherwise, return the most expensive (only one affordable)
    affordable = [price for price in laptops if price <= budget]

    if not affordable:  # nothing is affordable
        return 0

    return affordable[-1]
