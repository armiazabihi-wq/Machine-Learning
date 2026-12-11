import numpy as np


def analyze_gamers(data):
    """
    Räkna ut medelvärdet, typvärdet(n) och medianen för heltalsdatan.
    Returnera (mean, modes_list och median).
    """
    mean_val = float(np.mean(data))
    median_val = float(np.median(data))

    counts = {}
    for value in data:
        val_int = int(value)
        counts[val_int] = counts.get(val_int, 0) + 1

    max_count = max(counts.values())

    if max_count == 1:
        modes = []
    else:
        modes = sorted([num for num, count in counts.items() if count ==  max_count])

    return mean_val, modes, median_val

def analyze_percentiles_and_spread(data, percentiles = (10, 25, 50, 75, 95)):
    mean_val = float(np.mean(data))
    median_val = float(np.median(data))
    std_val = float(np.std(data))
    pct_val = np.percentiles(data, percentiles)
    return mean_val, median_val, std_val, pct_val