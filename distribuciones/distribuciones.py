import tkinter as tk
from tkinter import ttk, messagebox
import numpy as np
from shared.utils import add_hist

class DistribucionesScreen(ttk.Frame):
    def __init__(self, master, on_back):
        super().__init__(master)
        self.on_back = on_back
        self._build()

    def _build(self):
        top = ttk.Frame(self)
        top.pack(fill="x", padx=12, pady=10)
        ttk.Label(top, text="Distribuciones", font=("Segoe UI", 16, "bold")).pack(side="left")
        ttk.Button(top, text="Volver al menú", command=self.on_back).pack(side="right")

        container = ttk.Frame(self)
        container.pack(fill="both", expand=True, padx=12, pady=8)

        # --- Panel de continuas ---
        cont = ttk.LabelFrame(container, text="Continuas")
        cont.pack(side="left", fill="both", expand=True, padx=(0, 6))

        dist_choices_c = [
            "Uniforme(a,b)",
            "k–Erlang(k,λ)",
            "Exponencial(λ)",
            "Gamma(α,λ)",
            "Normal(μ,σ)",
            "Weibull(α,β)"
        ]
        self.sel_c = tk.StringVar(value=dist_choices_c[0])
        ttk.Combobox(cont, textvariable=self.sel_c, values=dist_choices_c, state="readonly", width=20).grid(row=0, column=0, padx=4, pady=4)

        ttk.Label(cont, text="Parámetro 1:").grid(row=0, column=1)
        self.c_p1 = ttk.Entry(cont, width=10)
        self.c_p1.grid(row=0, column=2)
        ttk.Label(cont, text="Parámetro 2:").grid(row=0, column=3)
        self.c_p2 = ttk.Entry(cont, width=10)
        self.c_p2.grid(row=0, column=4)
        ttk.Label(cont, text="n:").grid(row=0, column=5)
        self.c_n = ttk.Entry(cont, width=8)
        self.c_n.insert(0, "1000")
        self.c_n.grid(row=0, column=6)

        ttk.Button(cont, text="Generar", command=self._gen_cont).grid(row=0, column=7, padx=6)
        self.cont_plot = ttk.LabelFrame(cont, text="Gráfico")
        self.cont_plot.grid(row=1, column=0, columnspan=8, sticky="nsew", padx=4, pady=6)
        cont.grid_columnconfigure(tuple(range(8)), weight=1)
        cont.grid_rowconfigure(1, weight=1)

        # --- Panel de discretas ---
        disc = ttk.LabelFrame(container, text="Discretas")
        disc.pack(side="left", fill="both", expand=True, padx=(6, 0))

        dist_choices_d = [
            "Uniforme discreta(a,b)",
            "Bernoulli(p)",
            "Binomial(n,p)",
            "Poisson(λ)"
        ]
        self.sel_d = tk.StringVar(value=dist_choices_d[0])
        ttk.Combobox(disc, textvariable=self.sel_d, values=dist_choices_d, state="readonly", width=22).grid(row=0, column=0, padx=4, pady=4)

        ttk.Label(disc, text="Parámetro 1:").grid(row=0, column=1)
        self.d_p1 = ttk.Entry(disc, width=10)
        self.d_p1.grid(row=0, column=2)
        ttk.Label(disc, text="Parámetro 2:").grid(row=0, column=3)
        self.d_p2 = ttk.Entry(disc, width=10)
        self.d_p2.grid(row=0, column=4)
        ttk.Label(disc, text="n:").grid(row=0, column=5)
        self.d_n = ttk.Entry(disc, width=8)
        self.d_n.insert(0, "1000")
        self.d_n.grid(row=0, column=6)

        ttk.Button(disc, text="Generar", command=self._gen_disc).grid(row=0, column=7, padx=6)
        self.disc_plot = ttk.LabelFrame(disc, text="Gráfico")
        self.disc_plot.grid(row=1, column=0, columnspan=8, sticky="nsew", padx=4, pady=6)
        disc.grid_columnconfigure(tuple(range(8)), weight=1)
        disc.grid_rowconfigure(1, weight=1)

    # --- Funciones auxiliares ---
    def _clear_plot(self, frame):
        for child in frame.winfo_children():
            child.destroy()

    # --- Generar continuas ---
    def _gen_cont(self):
        dist = self.sel_c.get()
        try:
            n = int(self.c_n.get())
        except Exception:
            messagebox.showerror("Error", "n inválido.")
            return

        try:
            p1 = float(self.c_p1.get()) if self.c_p1.get() else None
            p2 = float(self.c_p2.get()) if self.c_p2.get() else None
        except Exception:
            messagebox.showerror("Error", "Los parámetros deben ser numéricos.")
            return

        if "Uniforme" in dist:
            if p1 is None or p2 is None:
                messagebox.showerror("Error", "Provee a y b.")
                return
            data = np.random.uniform(p1, p2, size=n)
            title = f"Uniforme({p1},{p2})"

        elif "Erlang" in dist:
            if p1 is None or p2 is None:
                messagebox.showerror("Error", "Provee k y λ.")
                return
            data = np.random.gamma(shape=p1, scale=1/p2, size=n)
            title = f"k–Erlang(k={p1},λ={p2})"

        elif "Exponencial" in dist:
            if p1 is None:
                messagebox.showerror("Error", "Provee λ.")
                return
            data = np.random.exponential(1/p1, size=n)
            title = f"Exponencial(λ={p1})"

        elif "Gamma" in dist:
            if p1 is None or p2 is None:
                messagebox.showerror("Error", "Provee α y λ.")
                return
            data = np.random.gamma(shape=p1, scale=1/p2, size=n)
            title = f"Gamma(α={p1},λ={p2})"

        elif "Normal" in dist:
            if p1 is None or p2 is None:
                messagebox.showerror("Error", "Provee μ y σ.")
                return
            data = np.random.normal(p1, p2, size=n)
            title = f"Normal(μ={p1},σ={p2})"

        elif "Weibull" in dist:
            if p1 is None or p2 is None:
                messagebox.showerror("Error", "Provee α y β.")
                return
            data = p2 * np.random.weibull(p1, size=n)
            title = f"Weibull(α={p1},β={p2})"

        else:
            messagebox.showerror("Error", "Distribución no reconocida.")
            return

        self._clear_plot(self.cont_plot)
        add_hist(self.cont_plot, data, f"Histograma - {title}")

    # --- Generar discretas ---
    def _gen_disc(self):
        dist = self.sel_d.get()
        try:
            n = int(self.d_n.get())
        except Exception:
            messagebox.showerror("Error", "n inválido.")
            return

        try:
            p1 = float(self.d_p1.get()) if self.d_p1.get() else None
            p2 = float(self.d_p2.get()) if self.d_p2.get() else None
        except Exception:
            messagebox.showerror("Error", "Los parámetros deben ser numéricos.")
            return

        if "Uniforme discreta" in dist:
            if p1 is None or p2 is None:
                messagebox.showerror("Error", "Provee a y b.")
                return
            data = np.random.randint(p1, p2 + 1, size=n)
            title = f"Uniforme discreta({p1},{p2})"

        elif "Bernoulli" in dist:
            if p1 is None:
                messagebox.showerror("Error", "Provee p.")
                return
            data = np.random.binomial(1, p1, size=n)
            title = f"Bernoulli(p={p1})"

        elif "Binomial" in dist:
            if p1 is None or p2 is None:
                messagebox.showerror("Error", "Provee n y p.")
                return
            data = np.random.binomial(int(p1), p2, size=n)
            title = f"Binomial(n={int(p1)},p={p2})"

        elif "Poisson" in dist:
            if p1 is None:
                messagebox.showerror("Error", "Provee λ.")
                return
            data = np.random.poisson(p1, size=n)
            title = f"Poisson(λ={p1})"

        else:
            messagebox.showerror("Error", "Distribución no reconocida.")
            return

        self._clear_plot(self.disc_plot)
        add_hist(self.disc_plot, data, f"Histograma - {title}")
