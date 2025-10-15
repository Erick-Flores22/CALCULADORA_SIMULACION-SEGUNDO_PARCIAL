
import tkinter as tk
from tkinter import ttk, messagebox
from shared.utils import add_hist, chi_square_uniform, sample_mean_variance, normalize_unit

class ProductosMediosScreen(ttk.Frame):
    def __init__(self, master, on_back):
        super().__init__(master)
        self.on_back = on_back
        self.plot_canvas = None
        self._build()

    def _build(self):
        top = ttk.Frame(self)
        top.pack(fill="x", padx=12, pady=10)

        ttk.Label(top, text="Productos Medios", font=("Segoe UI", 16, "bold")).pack(side="left")
        ttk.Button(top, text="Volver al menú", command=self.on_back).pack(side="right")

        frm = ttk.LabelFrame(self, text="Parámetros")
        frm.pack(fill="x", padx=12, pady=8)

        ttk.Label(frm, text="Semilla X0:").grid(row=0, column=0, sticky="w")
        self.x0 = ttk.Entry(frm, width=12)
        self.x0.grid(row=0, column=1, padx=4)

        ttk.Label(frm, text="Semilla X1:").grid(row=0, column=2, sticky="w")
        self.x1 = ttk.Entry(frm, width=12)
        self.x1.grid(row=0, column=3, padx=4)

        ttk.Label(frm, text="d (dígitos):").grid(row=0, column=4, sticky="w")
        self.d = ttk.Entry(frm, width=6)
        self.d.insert(0, "4")
        self.d.grid(row=0, column=5, padx=4)

        ttk.Label(frm, text="n (cantidad):").grid(row=0, column=6, sticky="w")
        self.n = ttk.Entry(frm, width=6)
        self.n.insert(0, "10")
        self.n.grid(row=0, column=7, padx=4)

        ttk.Button(frm, text="Generar", command=self.run).grid(row=0, column=8, padx=6)
        ttk.Button(frm, text="Pruebas", command=self.tests).grid(row=0, column=9, padx=6)
        ttk.Button(frm, text="Limpiar", command=self.clear).grid(row=0, column=10, padx=6)

        cols = ("i","xi-1","xi","yi = xi-1*xi","xi+1","ri")
        self.table = ttk.Treeview(self, columns=cols, show="headings", height=12)
        for c in cols:
            self.table.heading(c, text=c)
            self.table.column(c, anchor="center", width=130)
        self.table.pack(fill="x", padx=12, pady=6)

        self.plot_area = ttk.LabelFrame(self, text="Gráfico")
        self.plot_area.pack(fill="both", expand=True, padx=12, pady=8)

    def clear(self):
        for i in self.table.get_children():
            self.table.delete(i)
        if self.plot_canvas:
            self.plot_canvas.get_tk_widget().destroy()
            self.plot_canvas = None
        self.last_seq = []

    def run(self):
        self.clear()
        try:
            d = int(self.d.get())
            n = int(self.n.get())
            x0 = int(self.x0.get())
            x1 = int(self.x1.get())
        except Exception:
            messagebox.showerror("Error", "Verifica los parámetros.")
            return
        m = 10 ** d
        xs = [x0, x1]
        for i in range(1, n+1):
            y = xs[-1] * xs[-2]
            ystr = str(y).zfill(2 * d)
            center = (len(ystr) - d) // 2
            xnext = int(ystr[center:center + d])
            self.table.insert("", "end", values=(i, xs[-2], xs[-1], y, xnext, f"{xnext/m:.{d}f}"))
            xs.append(xnext)
        rs = normalize_unit(xs[2:], d)
        self.plot_canvas = add_hist(self.plot_area, rs, "Histograma (ri)")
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
        )
        messagebox.showinfo("Resultados de pruebas", msg)
