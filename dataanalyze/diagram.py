import matplotlib.pyplot as plt

def shows_histogram(data, title = "uppdelning av speltid", xlabel = "timmar per vecka" ):
    plt.hist(data, bins=10)
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel("Antal")
    plt.show()