"""
ejercicio345_ui.py

Versión con interfaz gráfica (tkinter) del ejercicio de
serialización y deserialización con el módulo json.

Basado en ejercicio345.py del curso:
  - cadena1 (str)  -- json.loads() -->  lista (list)
  - lista (list)   -- json.dumps() -->  cadena2 (str)

La UI muestra cada paso por separado, el tipo de dato en cada
momento y el resultado de la transformación.

No necesita contenedores Docker: trabaja con una cadena JSON
embebida, igual que el ejercicio original.
"""

import json
import tkinter as tk
from tkinter import ttk, messagebox


# Cadena JSON original del ejercicio345.py
CADENA1 = """
  [
      {
          "codigo":"1",
          "descripcion":"papas",
          "precio":"12"
      },
      {
          "codigo":"2",
          "descripcion":"naranjas",
          "precio":"25"
      }
  ]
"""


class Aplicacion:
    def __init__(self):
        self.ventana1 = tk.Tk()
        self.ventana1.title("Serialización y deserialización - módulo json")

        # Estado interno
        self.cadena1 = CADENA1
        self.lista = None
        self.cadena2 = None

        # ---------- Panel: cadena original ----------
        frame1 = ttk.LabelFrame(
            self.ventana1, text="Paso 1 · Cadena JSON original (str)"
        )
        frame1.grid(column=0, row=0, padx=10, pady=10, sticky="nsew")

        self.text_original = tk.Text(frame1, width=50, height=10, wrap="none")
        self.text_original.insert("1.0", self.cadena1)
        self.text_original.configure(state="disabled")
        self.text_original.grid(column=0, row=0, padx=10, pady=10)

        self.label_tipo1 = ttk.Label(
            frame1, text="", foreground="blue", font=("Consolas", 10, "bold")
        )
        self.label_tipo1.grid(column=0, row=1, padx=10, pady=(0, 10))

        # ---------- Botones de acción ----------
        frame_botones = ttk.Frame(self.ventana1)
        frame_botones.grid(column=0, row=1, padx=10, pady=5)

        self.boton_deserializar = ttk.Button(
            frame_botones,
            text="▼ Deserializar (json.loads)",
            command=self.deserializar,
            width=28,
        )
        self.boton_deserializar.grid(column=0, row=0, padx=5)

        self.boton_serializar = ttk.Button(
            frame_botones,
            text="▲ Serializar (json.dumps)",
            command=self.serializar,
            width=28,
            state="disabled",
        )
        self.boton_serializar.grid(column=1, row=0, padx=5)

        self.boton_reset = ttk.Button(
            frame_botones,
            text="⟲ Reiniciar",
            command=self.reiniciar,
            width=15,
        )
        self.boton_reset.grid(column=2, row=0, padx=5)

        # ---------- Panel: lista Python ----------
        frame2 = ttk.LabelFrame(
            self.ventana1, text="Paso 2 · Lista Python (list de dict)"
        )
        frame2.grid(column=0, row=2, padx=10, pady=10, sticky="nsew")

        self.text_lista = tk.Text(frame2, width=50, height=10, wrap="none")
        self.text_lista.configure(state="disabled")
        self.text_lista.grid(column=0, row=0, padx=10, pady=10)

        self.label_tipo2 = ttk.Label(
            frame2, text="", foreground="blue", font=("Consolas", 10, "bold")
        )
        self.label_tipo2.grid(column=0, row=1, padx=10, pady=(0, 10))

        # ---------- Panel: cadena serializada ----------
        frame3 = ttk.LabelFrame(
            self.ventana1, text="Paso 3 · Cadena JSON serializada (str)"
        )
        frame3.grid(column=0, row=3, padx=10, pady=10, sticky="nsew")

        self.text_serializada = tk.Text(frame3, width=50, height=6, wrap="char")
        self.text_serializada.configure(state="disabled")
        self.text_serializada.grid(column=0, row=0, padx=10, pady=10)

        self.label_tipo3 = ttk.Label(
            frame3, text="", foreground="blue", font=("Consolas", 10, "bold")
        )
        self.label_tipo3.grid(column=0, row=1, padx=10, pady=(0, 10))

        # ---------- Mensaje de estado ----------
        self.label_estado = ttk.Label(
            self.ventana1, text="Pulsa 'Deserializar' para comenzar",
            foreground="gray",
        )
        self.label_estado.grid(column=0, row=4, padx=10, pady=10)

        # Mostrar el tipo de la cadena original desde el inicio
        self.label_tipo1.config(text=f"tipo: {type(self.cadena1).__name__}")

        self.ventana1.mainloop()

    # ------------------------------------------------------------------
    # Acciones
    # ------------------------------------------------------------------
    def deserializar(self):
        """Paso 1 → Paso 2: json.loads(cadena) → lista"""
        try:
            self.lista = json.loads(self.cadena1)
        except json.JSONDecodeError as e:
            messagebox.showerror("Error al deserializar", str(e))
            return

        # Mostrar la lista en el Text
        self.text_lista.configure(state="normal")
        self.text_lista.delete("1.0", tk.END)
        self.text_lista.insert("1.0", self._formatear_lista(self.lista))
        self.text_lista.configure(state="disabled")

        # Mostrar tipo
        self.label_tipo2.config(text=f"tipo: {type(self.lista).__name__}")

        # Habilitar el siguiente paso
        self.boton_serializar.state(["!disabled"])
        self.label_estado.config(
            text="Deserialización correcta: str → list. Ahora puedes serializar."
        )

    def serializar(self):
        """Paso 2 → Paso 3: json.dumps(lista) → cadena"""
        if self.lista is None:
            messagebox.showwarning(
                "Orden incorrecto",
                "Primero debes deserializar la cadena original.",
            )
            return

        try:
            self.cadena2 = json.dumps(self.lista, indent=4, ensure_ascii=False)
        except (TypeError, ValueError) as e:
            messagebox.showerror("Error al serializar", str(e))
            return

        # Mostrar la cadena serializada
        self.text_serializada.configure(state="normal")
        self.text_serializada.delete("1.0", tk.END)
        self.text_serializada.insert("1.0", self.cadena2)
        self.text_serializada.configure(state="disabled")

        # Mostrar tipo
        self.label_tipo3.config(text=f"tipo: {type(self.cadena2).__name__}")

        self.label_estado.config(
            text="Serialización correcta: list → str. El ciclo está completo."
        )

    def reiniciar(self):
        """Vuelve al estado inicial (solo el Paso 1 visible)."""
        self.lista = None
        self.cadena2 = None

        for widget in (self.text_lista, self.text_serializada):
            widget.configure(state="normal")
            widget.delete("1.0", tk.END)
            widget.configure(state="disabled")

        self.label_tipo2.config(text="")
        self.label_tipo3.config(text="")

        self.boton_serializar.state(["disabled"])
        self.label_estado.config(
            text="Pulsa 'Deserializar' para comenzar", foreground="gray"
        )

    # ------------------------------------------------------------------
    # Utilidades
    # ------------------------------------------------------------------
    @staticmethod
    def _formatear_lista(lista):
        """Devuelve una representación legible de la lista de dicts."""
        lineas = []
        for i, elemento in enumerate(lista):
            lineas.append(f"[{i}] {elemento}")
        return "\n".join(lineas)


if __name__ == "__main__":
    aplicacion1 = Aplicacion()