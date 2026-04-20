import os
from src.line_plot import create_line_plot
from src.bar_chart import create_bar_chart
from src.scatter_plot import create_scatter_plot
from src.pie_chart import create_pie_chart

os.makedirs("plots", exist_ok=True)

create_line_plot()
create_bar_chart()
create_scatter_plot()
create_pie_chart()

print("All plots generated successfully!")