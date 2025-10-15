import tkinter as tk
from tkinter import ttk, messagebox
import numpy as np
import matplotlib.pyplot as plt

class Automata1DScreen(ttk.Frame):
    def __init__(self, master, on_back):
        super().__init__(master)
        self.on_back = on_back
        self._build()

    def _build(self):
        ttk.Label(self, text="Autómata Celular 1D", font=("Segoe UI", 16, "bold")).pack(pady=10)

        # Contenedor de entradas
        frame_inputs = ttk.Frame(self)
        frame_inputs.pack(pady=10)

        ttk.Label(frame_inputs, text="Configuración inicial (separado por comas):").grid(row=0, column=0, sticky="w")
        self.entry_config = ttk.Entry(frame_inputs, width=50)
        self.entry_config.insert(0, "0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0")
        self.entry_config.grid(row=1, column=0, columnspan=2, pady=5)

        ttk.Label(frame_inputs, text="Regla (ejemplo: 30, 90, 110):").grid(row=2, column=0, sticky="w")
        self.entry_rule = ttk.Entry(frame_inputs, width=10)
        self.entry_rule.insert(0, "30")
        self.entry_rule.grid(row=2, column=1, pady=5, sticky="w")

        ttk.Label(frame_inputs, text="Número de pasos (filas):").grid(row=3, column=0, sticky="w")
        self.entry_steps = ttk.Entry(frame_inputs, width=10)
        self.entry_steps.insert(0, "20")
        self.entry_steps.grid(row=3, column=1, pady=5, sticky="w")

        ttk.Button(self, text="Generar Automata", command=self.run_automata).pack(pady=15)
        ttk.Button(self, text="Volver al menú", command=self.on_back).pack()

    def run_automata(self):
        try:
            # Leer valores del usuario
            config = [int(x.strip()) for x in self.entry_config.get().split(",")]
            rule = int(self.entry_rule.get())
            steps = int(self.entry_steps.get())
            if rule < 0 or rule > 255:
                raise ValueError("La regla debe estar entre 0 y 255")
        except ValueError as e:
            messagebox.showerror("Error", f"Entrada inválida: {e}")
            return

        n = len(config)
        grid = np.zeros((steps, n), dtype=int)
        grid[0] = config

        # Convertir número de regla a bits
        bin_rule = np.array([int(x) for x in np.binary_repr(rule, 8)], dtype=int)

        # Generar evolución
        for i in range(1, steps):
            for j in range(1, n-1):
                pattern = (grid[i-1, j-1] << 2) | (grid[i-1, j] << 1) | grid[i-1, j+1]
                grid[i, j] = bin_rule[7 - pattern]

        # Mostrar resultado
        plt.figure(figsize=(8, 6))
        plt.imshow(grid, cmap="winter", interpolation="nearest")
        plt.title(f"Autómata Celular 1D - Regla {rule}")
        plt.xlabel("Celdas")
        plt.ylabel("Generaciones")
        plt.show()
