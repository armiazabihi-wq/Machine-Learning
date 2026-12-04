import numpy as np
import diagram
from data import extrema_gamers, gamer_speltid
from statistics import analyze_gamers

def print_statistics(rubrik, data_array):
    mean_val, modes, median_val = analyze_gamers(data_array)

    print(f"\n {rubrik} (n = {len(data_array)})")
    print(f"medelvärde (Mean): {mean_val:.2f} timar")
    print(f"Median:             {median_val:.2f} timmar")
    if modes:
        print(f"Typvärde (Mode):   {modes} timmarr")
    else:
        print("typvärde (mode): ingen tydlig typvärde (all värde unika)")
        return mean_val, median_val

gamer_data = gamer_speltid()
print("")

data_list = some_values()

print("Hur många värden som finns i res" , len(data_list))
print("Första tio värdena:", data_list[:10]) 

diagram.shows_histogram(data_list)

