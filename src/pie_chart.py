import matplotlib.pyplot as plt

def create_pie_chart():
    sizes = [20, 30, 25, 25]
    labels = ['Python', 'Java', 'C++', 'JavaScript']

    plt.figure()
    plt.pie(sizes, labels=labels, autopct='%1.1f%%')
    plt.title("Pie Chart")
    plt.savefig("plots/pie_chart.png", dpi=300, bbox_inches="tight")
    plt.close()