import numpy as np
import diagram
from data import extrema_gamers, gamer_speltid, get_waiting_times_queue, get_independtly_pizza, get_related_pizza, get_spedrun_times, get_same_mean_different_spread
from statistics import analyze_gamers, analyze_percentiles_and_spread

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
print("mängden värde i datan:", len(gamer_data))
print("De första 10 värdrena:", gamer_data[:10])

mean_1, median_1 = print_statistics("Data normal spelare", gamer_data)
diagram.shows_histogram(gamer_data, title= "speltid varje vecka (100 players, 0-25h)")

extreme_spelare = extrema_gamers()
gamer_data_extreme = np.concatenate((gamer_data, extreme_spelare))

mean_2, median_2 = print_statistics("med 5 extreme players", gamer_data_extreme)
diagram.shows_histogram(gamer_data_extreme, title = "speltid samt 5 extremaspelare (60-80 H)")

print("\n jämför förre samt efter extremavärden")
print(f"skillnad i medlvärde: +{mean_2 - mean_1:.2f} timmmar")
print(f"skilnda i median: +{median_2 - median_1:.2f} timar")


kö_1 = get_waiting_times_queue(20, 2, 200)
kö_2 = get_waiting_times_queue(20, 9, 200)

diagram.shows_histogram(kö_1, title = "kö 1 (low spridning)", xlabel = "vänttid (min)")
diagram.shows_histogram(kö_2, title = "Kö 2 (hög spridning)", xlabel = "Väntedtid (min)")

mean_1, med_1, std_1, _ = analyze_percentiles_and_spread(kö_1)
mean_2, med_2, std_2, _ = analyze_percentiles_and_spread(kö_2)

print(f"\nkö 1 mean: {mean_1:.2f}, median: {med_1:.2f}, std: {std_1:.2f}")
print(f"\nkö 2 mean: {mean_2:.2f}, median: {median_2:.2f}, std: {std_2:.2f}")



speedrun = get_spedrun_times(mean_time = 120, std_time = 15, antal = 1000)
_, _, _, pct = analyze_percentiles_and_spread(speedrun)
print("\nSpeedrun percentile (10, 25, 50, 75, 90): "f"{[round(float(x), 2) for x in pct]}")


pizza_ind, scores_ind = get_independtly_pizza()
diagram.show_scatter(pizza_ind, scores_ind, "pizza vs score (de e eoberoende)", "antal pizza slices", "score",)

pizza_rel, scores_rel = get_related_pizza()
diagram.show_scatter(pizza_rel, scores_rel, "pizza vs score (de e i samband)", "antal pizzaslices", "scores",)

bred_data, smal_data = get_same_mean_different_spread()
m_bred, med_bred, std_bred, _ = analyze_percentiles_and_spread(bred_data)
m_smal, med_smal, std_smal, _ = analyze_percentiles_and_spread(smal_data)
print(f"\nfördjupning bred mean: {m_bred:.2f}, median: {med_bred:.2f}, std:"f"{std_bred:.2f}")
print(f"\nfördjupning smal mean: {m_smal:.2f}, median: {med_smal:.2f}, std:"f"{std_smal:.2f}")

diagram.shows_histogram(bred_data, title = "fördjupning: bred spridning", xlabel = "värde")
diagram.shows_histogram(smal_data, title = "fördjupning: smal spridning", xlabel = "värde")