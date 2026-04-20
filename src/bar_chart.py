import matplotlib.pyplot as plt

def create_bar_chart():
    x = ['A','B','C','D','E']
    y = [5,7,3,8,6]

    plt.figure()
    plt.bar(x, y)
    plt.title("Bar Chart")
    plt.savefig("plots/bar_chart.png", dpi=300, bbox_inches="tight")
    plt.close()