import math

def calculate_phase_assessment(n, phi, j):
    res = (1 / (2 ** (2 * n))) * (((math.sin(math.pi * ((2 ** n) * phi - j))) ** 2) / (math.sin(math.pi * (phi - (j / (2 ** n))))) ** 2)
    return round(res, 3)

for n in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]:
    print(f"\nДля n={n}:")
    max_value = -1
    max_j = -1

    for j in range(2 ** n):
        result = calculate_phase_assessment(n, 0.3, j)
        # print(f"j={j}: {result}")
        if result > max_value:
            max_value = result
            max_j = j

    print(f"максимум при j={max_j}: {max_value}")