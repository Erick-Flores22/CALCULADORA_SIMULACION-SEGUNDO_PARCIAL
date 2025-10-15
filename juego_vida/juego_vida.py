import tkinter as tk
from tkinter import ttk
import numpy as np

class JuegoVidaScreen(ttk.Frame):
    def __init__(self, master, on_back, rows=40, cols=40, cellsize=20):
        super().__init__(master)
        self.on_back = on_back
        self.rows = rows
        self.cols = cols
        self.cellsize = cellsize
        self.running = False
        self.speed_ms = 200
        self.grid_state = np.zeros((rows, cols), dtype=int)
        self._build()

    def _build(self):
        top = ttk.Frame(self)
        top.pack(fill="x", padx=10, pady=6)
        ttk.Label(top, text="Juego de la Vida de Conway", font=("Segoe UI", 16, "bold")).pack(side="left")
        ttk.Button(top, text="Volver al menú", command=self.on_back).pack(side="right")

        controls = ttk.Frame(self)
        controls.pack(pady=6)
        ttk.Button(controls, text="Iniciar", command=self.start).grid(row=0, column=0, padx=3)
        ttk.Button(controls, text="Pausar", command=self.pause).grid(row=0, column=1, padx=3)
        ttk.Button(controls, text="Paso", command=self.step).grid(row=0, column=2, padx=3)
        ttk.Button(controls, text="Limpiar", command=self.clear).grid(row=0, column=3, padx=3)
        ttk.Label(controls, text="Velocidad (ms):").grid(row=0, column=4)
        self.speed_entry = ttk.Entry(controls, width=6)
        self.speed_entry.insert(0, "200")
        self.speed_entry.grid(row=0, column=5)

        # --- Canvas con fondo verde ---
        self.canvas = tk.Canvas(self, width=self.cols*self.cellsize, height=self.rows*self.cellsize, bg="#1d7632", highlightthickness=0)
        self.canvas.pack(padx=10, pady=10)
        self.canvas.bind("<Button-1>", self.toggle_cell)

        self._draw_grid()
        self._draw_cells()

    # --- Dibujar cuadrícula ---
    def _draw_grid(self):
        for i in range(self.rows + 1):
            y = i * self.cellsize
            self.canvas.create_line(0, y, self.cols*self.cellsize, y, fill="#0f4c1d", width=1)
        for j in range(self.cols + 1):
            x = j * self.cellsize
            self.canvas.create_line(x, 0, x, self.rows*self.cellsize, fill="#0f4c1d", width=1)

    # --- Dibujar celdas ---
    def _draw_cells(self):
        self.canvas.delete("cell")
        for r in range(self.rows):
            for c in range(self.cols):
                if self.grid_state[r, c] == 1:
                    x1 = c * self.cellsize + 1
                    y1 = r * self.cellsize + 1
                    x2 = x1 + self.cellsize - 1
                    y2 = y1 + self.cellsize - 1
                    # Color similar al azul/púrpura de tus ejemplos
                    self.canvas.create_rectangle(x1, y1, x2, y2, fill="#4b2c8a", outline="#4b2c8a", tags="cell")

    # --- Interacción ---
    def toggle_cell(self, event):
        c = event.x // self.cellsize
        r = event.y // self.cellsize
        if 0 <= r < self.rows and 0 <= c < self.cols:
            self.grid_state[r, c] = 1 - self.grid_state[r, c]
            self._draw_cells()

    def start(self):
        self.running = True
        try:
            self.speed_ms = int(self.speed_entry.get())
        except ValueError:
            self.speed_ms = 200
        self._loop()

    def pause(self):
        self.running = False

    def clear(self):
        self.grid_state[:] = 0
        self._draw_cells()

    # --- Motor principal ---
    def step(self):
        new = np.zeros_like(self.grid_state)
        for r in range(self.rows):
            for c in range(self.cols):
                n = self._neighbours(r, c)
                if self.grid_state[r, c] == 1 and n in (2, 3):
                    new[r, c] = 1
                elif self.grid_state[r, c] == 0 and n == 3:
                    new[r, c] = 1
        self.grid_state = new
        self._draw_cells()

    def _loop(self):
        if not self.running:
            return
        self.step()
        self.after(self.speed_ms, self._loop)

    def _neighbours(self, r, c):
        total = 0
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                if dr == 0 and dc == 0:
                    continue
                rr = (r + dr) % self.rows
                cc = (c + dc) % self.cols
                total += self.grid_state[rr, cc]
        return total
