
import numpy as np
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

def center_window(win, w=1100, h=700):
    win.update_idletasks()
    sw = win.winfo_screenwidth()
    sh = win.winfo_screenheight()
    x = (sw - w) // 2
    y = (sh - h) // 2
    win.geometry(f"{w}x{h}+{x}+{y}")

def add_hist(parent, values, title="Histograma", xlabel="Valores", ylabel="Frecuencia"):
    fig = Figure(figsize=(5,3), dpi=100)
    ax = fig.add_subplot(111)
    ax.hist(values, bins=10, edgecolor="black")
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    canvas = FigureCanvasTkAgg(fig, master=parent)
    canvas.draw()
    canvas.get_tk_widget().pack(fill="both", expand=True)
    return canvas

def chi_square_uniform(sample, k=10):
    n = len(sample)
    if n == 0:
        return None
    counts, _ = np.histogram(sample, bins=k, range=(0.0, 1.0))
    expected = n / k
    chi = np.sum((counts - expected) ** 2 / expected)
    return float(chi)

def sample_mean_variance(sample):
    if len(sample) == 0:
        return (None, None)
    mean = float(np.mean(sample))
    var = float(np.var(sample, ddof=0))
    return mean, var

def normalize_unit(int_values, d):
    m = 10 ** d
    return [v / m for v in int_values]
