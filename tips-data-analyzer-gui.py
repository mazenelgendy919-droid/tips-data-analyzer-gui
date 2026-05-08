import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import messagebox

df = sns.load_dataset('tips')

def calculate_stats(column):
    results = []
    data = df[column]

    if var_mean.get(): results.append(f"Mean: {data.mean():.2f}")
    if var_median.get(): results.append(f"Median: {data.median():.2f}")

    if var_mode.get():
        mode_val = data.mode()
        if not mode_val.empty:
            modes = ", ".join(map(str, mode_val.tolist()))
            results.append(f"Mode: {modes}")

    if var_range.get(): results.append(f"Range: {(data.max() - data.min()):.2f}")
    if var_var.get(): results.append(f"Variance: {data.var():.2f}")
    if var_std.get(): results.append(f"Standard Deviation: {data.std():.2f}")

    return results

def plot_graphs(column):
    plots = []
    if var_bar.get(): plots.append('bar')
    if var_scatter.get(): plots.append('scatter')
    if var_hist.get(): plots.append('hist')
    if var_box.get(): plots.append('box')
    if var_pie.get(): plots.append('pie')

    if not plots:
        return

    sns.set_style("whitegrid")
    n = len(plots)
    
    fig, axes = plt.subplots(1, n, figsize=(5 * n, 5), squeeze=False)

    for i, p in enumerate(plots):
        ax = axes[0, i]

        if p == 'bar':
            sns.barplot(x='day', y=column, data=df, ax=ax)
            ax.set_title(f'Average {column} per Day')

        elif p == 'scatter':
            sns.scatterplot(x=column, y='tip', data=df, ax=ax)
            ax.set_title(f'{column} vs Tip')

        elif p == 'hist':
            sns.histplot(df[column], kde=True, ax=ax)
            ax.set_title(f'Distribution of {column}')

        elif p == 'box':
            sns.boxplot(x='day', y=column, data=df, ax=ax)
            ax.set_title(f'{column} Distribution by Day')

        elif p == 'pie':
            df['time'].value_counts().plot.pie(autopct='%1.1f%%', ax=ax)
            ax.set_title('Lunch vs Dinner Distribution')
            ax.set_ylabel('')

    plt.tight_layout()
    plt.show()

def process_request():
    column = selected_column.get()
    stats = calculate_stats(column)

    if not stats and not any([var_bar.get(), var_scatter.get(), var_hist.get(), var_box.get(), var_pie.get()]):
        messagebox.showwarning("Warning", "Please select at least one option")
        return

    if stats:
        messagebox.showinfo("Statistical Results", "\n".join(stats))

    plot_graphs(column)

root = tk.Tk()
root.title("Data Analyzer (Tips Dataset)")
root.geometry("450x650")

tk.Label(root, text="Tips Dataset Analyzer", font=('Arial', 14, 'bold')).pack(pady=10)

tk.Label(root, text="Select Column:").pack()
selected_column = tk.StringVar()
column_menu = tk.OptionMenu(root, selected_column, 'total_bill', 'tip', 'size')
column_menu.pack()
selected_column.set('total_bill')

tk.Label(root, text="Statistics", font=('Arial', 12, 'bold')).pack(pady=5)
var_mean, var_median, var_mode = tk.BooleanVar(), tk.BooleanVar(), tk.BooleanVar()
var_range, var_var, var_std = tk.BooleanVar(), tk.BooleanVar(), tk.BooleanVar()

for text, var in [("Mean", var_mean), ("Median", var_median), ("Mode", var_mode),
                  ("Range", var_range), ("Variance", var_var), ("Standard Deviation", var_std)]:
    tk.Checkbutton(root, text=text, variable=var).pack(anchor='w', padx=50)

tk.Label(root, text="Plots", font=('Arial', 12, 'bold')).pack(pady=5)
var_bar, var_scatter, var_hist = tk.BooleanVar(), tk.BooleanVar(), tk.BooleanVar()
var_box, var_pie = tk.BooleanVar(), tk.BooleanVar()

for text, var in [("Bar Plot", var_bar), ("Scatter Plot", var_scatter), ("Histogram", var_hist),
                  ("Box Plot", var_box), ("Pie Chart", var_pie)]:
    tk.Checkbutton(root, text=text, variable=var).pack(anchor='w', padx=50)

tk.Button(root, text="Generate Results", command=process_request,
          bg="green", fg="white", font=('Arial', 11, 'bold')).pack(pady=20)

tk.Label(root, text="Dataset: seaborn tips", fg="gray").pack(side='bottom', pady=10)

root.mainloop()