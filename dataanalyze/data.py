import numpy as np

def create_data():
    data = np.random.uniform(0.0, 100.0, 100)
    return data

def gamer_speltid(antal=100, min_timmar=0, max_timmar=25):
    data = np.random.randint(min_timmar, max_timmar + 1, size=antal)
    return data

def extrema_gamers(antal=5, min_timmar=60, max_timmar=80):
    data = np.random.randint(min_timmar, max_timmar + 1, size=antal)
    return data

def get_waiting_times_queue(mean_wait, std_wait, antal = 200):
    waiting_times = np.random.normal(mean_wait, std_wait, antal)
    return np.clip(waiting_times, 0, None)

def get_spedrun_times(mean_time = 120, std_time = 15, antal = 1000):
    times = np.random.normal(mean_time, std_time, antal)
    return np.clip(times, 0, None)

def get_independtly_pizza(antal = 100):
    pizza = np.random.randint(0, 10, size = antal)
    scores = np.random.randint(0, 101, size = antal)
    return pizza, scores

def get_related_pizza(antal = 100, noise_std = 8):
    pizza = np.random.randint(0, 10, size = antal)
    noise = np.random.normal(0, noise_std, size = antal)
    scores = 45 + 5 * pizza + noise
    return pizza, np.clip(scores, 0, 100)

def get_same_mean_different_spread(antal = 500):
    bred = np.random.normal(50, 25, antal)
    smal = np.random.normal(50, 4, antal)
    return bred, smal

