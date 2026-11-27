import numpy as np

def analyze_prices(prices):
    average = np.mean(prices)
    middle = np.median(prices)
    return average, middle

bike_prices = [ 1200, 1100, 1200, 1300, 4500 ]
mean_price, median_price = analyze_prices(bike_prices)
print("Medelpris:", mean_price)
print("Medianpris:", median_price)

