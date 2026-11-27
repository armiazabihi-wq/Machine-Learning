import numpy as np

def create_data():
    data = np.random.uniform(0.0, 100.0, 100)
    return data

def some_values():
    data = np.random.uniform( 75, 10, 20, 30, 30, 30, 40 )
    return data

def only_fives():
    data = np.random.uniform( 5, 5, 5, 5, 5)
    return data

def gamer_speltid(antal=100, min_timmar=0, max_timmar=25):
    data = np.random.randint(min_timmar, max_timmar + 1, size=antal)
    return data

def extrema_gamers(antal=5, min_timmar=60, max_timmar=80):
    data = np.random.randint(min_timmar, max_timmar + 1, size=antal)
    return data