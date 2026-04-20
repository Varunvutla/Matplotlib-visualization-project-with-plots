import matplotlib.pyplot as plt

def create_line_plot():
    x = [1,2,3,4,5]
    y = [10,20,30,40,50]

    plt.figure()
    plt.plot(x, y, marker='o')
    plt.title("Line Plot")
    plt.xlabel("X-axis")
    plt.ylabel("Y-axis")
    plt.savefig("plots/line_plot.png", dpi=300, bbox_inches="tight")
    plt.close()