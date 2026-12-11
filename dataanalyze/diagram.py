import matplotlib.pyplot as plt

def shows_histogram(data, title = "uppdelning av speltid", xlabel = "timmar per vecka" ):
    plt.hist(data, bins=10)
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel("Antal")
    plt.show(block = False)
    plt.pause(0.1)

def show_scatter(x, y, title, xlabel, ylabel):
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.scatter(x, y)
    plt.show()