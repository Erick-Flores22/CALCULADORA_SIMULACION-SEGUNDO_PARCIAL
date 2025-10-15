import tkinter as tk
from tkinter import ttk
from shared.utils import center_window

# Importar pantallas
from algoritmos.cuadrados_medios import CuadradosMediosScreen
from algoritmos.productos_medios import ProductosMediosScreen
from algoritmos.multiplicador_constante import MultiplicadorConstanteScreen
from distribuciones.distribuciones import DistribucionesScreen
from juego_vida.juego_vida import JuegoVidaScreen
from automata.automata_1d import Automata1DScreen


class ScreenManager(ttk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.pack(fill="both", expand=True)
        self.current = None
        self.show_menu()

    # ---- Limpiar pantalla actual ----
    def _clear(self):
        if self.current is not None:
            self.current.destroy()
            self.current = None

    # ---- Menú principal ----
    def show_menu(self):
        self._clear()

        frm = ttk.Frame(self)
        frm.pack(fill="both", expand=True, padx=30, pady=30)

        ttk.Label(
            frm,
            text="CALCULADORA - SIMULACIÓN",
            font=("Segoe UI", 22, "bold")
        ).pack(pady=20)

        ttk.Label(
            frm,
            text="Seleccione una categoría para comenzar:",
            font=("Segoe UI", 12)
        ).pack(pady=10)

        buttons = ttk.Frame(frm)
        buttons.pack(pady=20)

        # Fila principal de botones
        ttk.Button(
            buttons, text="ALGORITMOS", command=self._alg_menu, width=24
        ).grid(row=0, column=0, padx=15, pady=15)

        ttk.Button(
            buttons, text="DISTRIBUCIONES", command=self._dist_screen, width=24
        ).grid(row=0, column=1, padx=15, pady=15)

        ttk.Button(
            buttons,
            text="JUEGO DE LA VIDA DE CONWAY",
            command=self._juego_screen,
            width=32
        ).grid(row=0, column=2, padx=15, pady=15)

        # Botón de autómata 1D separado
        ttk.Button(
            frm,
            text="AUTÓMATA CELULAR 1D",
            command=self.open_automata,
            width=30
        ).pack(pady=25)

        ttk.Label(
            frm,
            text="© 2025 - Proyecto de Simulación",
            font=("Segoe UI", 9, "italic")
        ).pack(side="bottom", pady=10)

        self.current = frm

    # ---- Submenú: Algoritmos ----
    def _alg_menu(self):
        self._clear()
        frm = ttk.Frame(self)
        frm.pack(fill="both", expand=True, padx=30, pady=30)

        ttk.Label(frm, text="ALGORITMOS", font=("Segoe UI", 18, "bold")).pack(pady=12)

        grid = ttk.Frame(frm)
        grid.pack(pady=10)

        ttk.Button(
            grid, text="Cuadrados Medios",
            command=lambda: self._mount(CuadradosMediosScreen),
            width=25
        ).grid(row=0, column=0, padx=15, pady=10)

        ttk.Button(
            grid, text="Productos Medios",
            command=lambda: self._mount(ProductosMediosScreen),
            width=25
        ).grid(row=0, column=1, padx=15, pady=10)

        ttk.Button(
            grid, text="Multiplicador Constante",
            command=lambda: self._mount(MultiplicadorConstanteScreen),
            width=25
        ).grid(row=0, column=2, padx=15, pady=10)

        ttk.Button(frm, text="Volver al menú", command=self.show_menu, width=20).pack(pady=20)
        self.current = frm

    # ---- Pantalla Distribuciones ----
    def _dist_screen(self):
        self._mount(DistribucionesScreen)

    # ---- Pantalla Juego de la Vida ----
    def _juego_screen(self):
        self._mount(JuegoVidaScreen)

    # ---- Pantalla Autómata Celular 1D ----
    def open_automata(self):
        self._mount(Automata1DScreen)

    # ---- Cargar pantalla ----
    def _mount(self, screen_cls):
        self._clear()
        scr = screen_cls(self, on_back=self.show_menu)
        scr.pack(fill="both", expand=True)
        self.current = scr


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("CALCULADORA - SIMULACIÓN")
        center_window(self, 1200, 800)

        # Estilo moderno ttk
        style = ttk.Style(self)
        try:
            self.call("source", "sun-valley.tcl")
            style.theme_use("sun-valley-dark")
        except Exception:
            style.theme_use("clam")  # fallback para Windows
            self.configure(bg="#ECECEC")

        ScreenManager(self)


if __name__ == "__main__":
    App().mainloop()
