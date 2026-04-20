import matplotlib.pyplot as plt

def create_scatter_plot():
    x = [1,2,3,4,5]
    y = [15,25,35,20,30]

    plt.figure()
    plt.scatter(x, y)
    plt.title("Scatter Plot")
    plt.savefig("plots/scatter_plot.png", dpi=300, bbox_inches="tight")
    plt.close()