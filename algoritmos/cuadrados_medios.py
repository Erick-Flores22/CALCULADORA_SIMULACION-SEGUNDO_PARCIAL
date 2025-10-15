
import tkinter as tk
from tkinter import ttk, messagebox
from tkinter.scrolledtext import ScrolledText
from shared.utils import add_hist, chi_square_uniform, sample_mean_variance, normalize_unit

class CuadradosMediosScreen(ttk.Frame):
    def __init__(self, master, on_back):
        super().__init__(master)
        self.on_back = on_back
        self.plot_canvas = None
        self._build()

    def _build(self):
        top = ttk.Frame(self)
        top.pack(fill="x", padx=12, pady=10)

        ttk.Label(top, text="Cuadrados Medios", font=("Segoe UI", 16, "bold")).pack(side="left")
        ttk.Button(top, text="Volver al menú", command=self.on_back).pack(side="right")

        frm = ttk.LabelFrame(self, text="Parámetros")
        frm.pack(fill="x", padx=12, pady=8)

        ttk.Label(frm, text="Semilla X0 (d dígitos, d par):").grid(row=0, column=0, sticky="w")
        self.seed_entry = ttk.Entry(frm, width=16)
        self.seed_entry.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(frm, text="d (dígitos):").grid(row=0, column=2, sticky="w")
        self.d_entry = ttk.Entry(frm, width=6)
        self.d_entry.insert(0, "4")
        self.d_entry.grid(row=0, column=3, padx=5, pady=5)

        ttk.Label(frm, text="n (cantidad):").grid(row=0, column=4, sticky="w")
        self.n_entry = ttk.Entry(frm, width=6)
        self.n_entry.insert(0, "10")
        self.n_entry.grid(row=0, column=5, padx=5, pady=5)

        actions = ttk.Frame(frm)
        actions.grid(row=0, column=6, padx=8)
        ttk.Button(actions, text="Generar", command=self.run).pack(side="left", padx=3)
        ttk.Button(actions, text="Pruebas", command=self.tests).pack(side="left", padx=3)
        ttk.Button(actions, text="Limpiar", command=self.clear).pack(side="left", padx=3)

        cols = ("i","xi","yi = xi^2","xi+1","ri=xi/m")
        self.table = ttk.Treeview(self, columns=cols, show="headings", height=12)
        for c in cols:
            self.table.heading(c, text=c)
            self.table.column(c, anchor="center", width=150)
        self.table.pack(fill="x", padx=12, pady=6)

        self.steps = ScrolledText(self, height=7)
        self.steps.pack(fill="both", expand=False, padx=12, pady=6)

        self.plot_area = ttk.LabelFrame(self, text="Gráfico")
        self.plot_area.pack(fill="both", expand=True, padx=12, pady=8)

    def clear(self):
        for i in self.table.get_children():
            self.table.delete(i)
        self.steps.delete("1.0", "end")
        if self.plot_canvas:
            self.plot_canvas.get_tk_widget().destroy()
            self.plot_canvas = None
        self.last_seq = []

    def run(self):
        self.clear()
        try:
            d = int(self.d_entry.get())
            n = int(self.n_entry.get())
            x = int(self.seed_entry.get())
        except Exception:
            messagebox.showerror("Error", "Verifica d, n y la semilla.")
            return
        if d % 2 != 0:
            messagebox.showwarning("Atención", "d debería ser par para cuadrados medios.")
        m = 10 ** d

        xs = [x]
        ys = []
        for i in range(n):
            y = xs[-1] ** 2
            ystr = str(y).zfill(2 * d)
            center = (len(ystr) - d) // 2
            xnext = int(ystr[center:center + d])
            ys.append(int(ystr))
            xs.append(xnext)
            self.table.insert("", "end", values=(i, xs[-2], ystr, xnext, f"{xnext/m:.{d}f}"))

        rs = normalize_unit(xs[1:], d)
        self.plot_canvas = add_hist(self.plot_area, rs, "Histograma (ri)")
        self.steps.insert("end", "Cálculo paso a paso:\n")
        for i in range(n):
            self.steps.insert("end", f"y{i} = ({xs[i]})^2 = {ys[i]}\n")
        self.last_seq = rs

    def tests(self):
        if not hasattr(self, "last_seq") or not self.last_seq:
            messagebox.showinfo("Info", "Primero genera la secuencia.")
            return
        seq = self.last_seq
        k = 10
        chi = chi_square_uniform(seq, k=k)
        mean, var = sample_mean_variance(seq)
        exp_mean = 0.5
        exp_var = 1/12
        msg = (
            "PRUEBAS DE ALEATORIEDAD\n"
            f"- Media muestral = {mean:.5f} (esperada 0.5)\n"
            f"- Varianza muestral = {var:.5f} (esperada 1/12 ≈ {exp_var:.5f})\n"
            f"- Uniformidad Ji-cuadrada (k={k}) = {chi:.5f}\n"
            "Compara con la tabla Ji-cuadrada para tu α y gl = k-1.\n"
        )
        messagebox.showinfo("Resultados de pruebas", msg)
