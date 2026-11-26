"""
ejercicio342_ui.py

Versión con interfaz gráfica (tkinter) del ejercicio de consumo de JSON.
Adaptada del ejercicio342.py del curso para consumir el endpoint del
proyecto python-json-docker (PHP + PostgreSQL en Docker).

Endpoint original:
    http://localhost/pythonya/retornararticulos.php
Endpoint adaptado:
    http://localhost:8080/retornararticulos.php   (servicio 'web' de Compose)

Requisito: los contenedores deben estar en ejecución:
    docker compose up -d
"""

from urllib import request, error
import json
import tkinter as tk
from tkinter import ttk, messagebox


# URL del endpoint servido por el contenedor 'web'
URL = "http://localhost:8080/retornararticulos.php"


class Aplicacion:
    def __init__(self):
        self.ventana1 = tk.Tk()
        self.ventana1.title("Artículos - python-json-docker")

        # --- Etiquetas fijas y valores ---
        self.label1 = ttk.Label(text="Código:", width=25)
        self.label1.grid(column=0, row=0, padx=10, pady=10)
        self.label2 = ttk.Label(text="", width=25)
        self.label2.grid(column=1, row=0, padx=10, pady=10)

        self.label3 = ttk.Label(text="Descripción:", width=25)
        self.label3.grid(column=0, row=1, padx=10, pady=10)
        self.label4 = ttk.Label(text="", width=25)
        self.label4.grid(column=1, row=1, padx=10, pady=10)

        self.label5 = ttk.Label(text="Precio:", width=25)
        self.label5.grid(column=0, row=2, padx=10, pady=10)
        self.label6 = ttk.Label(text="", width=25)
        self.label6.grid(column=1, row=2, padx=10, pady=10)

        # --- Indicador de posición (mejora sobre el original) ---
        self.label7 = ttk.Label(text="", width=25, anchor="center")
        self.label7.grid(column=0, row=3, columnspan=2, padx=10, pady=(0, 10))

        # --- Botones ---
        self.boton1 = ttk.Button(
            self.ventana1, text="Anterior", command=self.anterior, width=25
        )
        self.boton1.grid(column=0, row=4, padx=10, pady=10)

        self.boton2 = ttk.Button(
            self.ventana1, text="Siguiente", command=self.siguiente, width=25
        )
        self.boton2.grid(column=1, row=4, padx=10, pady=10)

        # --- Datos y estado ---
        self.articulos = []
        self.indice = 0

        # Cargar artículos desde el endpoint
        self.recuperar_articulos()

        # Mostrar el primero (o indicar que no hay datos)
        if self.articulos:
            self.mostrar_articulo()
        else:
            self.label7.config(text="No se pudieron cargar los artículos")
            self.boton1.state(["disabled"])
            self.boton2.state(["disabled"])

        # --- Atajos de teclado (mejora) ---
        self.ventana1.bind("<Left>", lambda e: self.anterior())
        self.ventana1.bind("<Right>", lambda e: self.siguiente())

        self.ventana1.mainloop()

    def anterior(self):
        if self.indice > 0:
            self.indice -= 1
            self.mostrar_articulo()

    def siguiente(self):
        if self.indice < len(self.articulos) - 1:
            self.indice += 1
            self.mostrar_articulo()

    def recuperar_articulos(self):
        """Descarga el JSON del endpoint y lo convierte en lista de dicts."""
        try:
            pagina = request.urlopen(URL, timeout=10)
            datos = pagina.read().decode("utf-8")
            self.articulos = json.loads(datos)
        except error.URLError as e:
            messagebox.showerror(
                "Error de conexión",
                f"No se pudo conectar a:\n{URL}\n\n"
                f"Detalle: {e.reason}\n\n"
                "¿Está el contenedor 'web' en ejecución?\n"
                "Ejecuta: docker compose up -d",
            )
            self.articulos = []
        except (json.JSONDecodeError, error.HTTPError) as e:
            messagebox.showerror(
                "Error al leer el JSON",
                f"Respuesta no válida del servidor:\n{e}",
            )
            self.articulos = []

    def mostrar_articulo(self):
        if not self.articulos:
            return

        art = self.articulos[self.indice]
        self.label2.config(text=str(art["codigo"]))
        self.label4.config(text=art["descripcion"])
        self.label6.config(text=str(art["precio"]))
        self.label7.config(
            text=f"Artículo {self.indice + 1} de {len(self.articulos)}"
        )

        # Habilitar/deshabilitar botones según la posición
        if self.indice > 0:
            self.boton1.state(["!disabled"])
        else:
            self.boton1.state(["disabled"])

        if self.indice < len(self.articulos) - 1:
            self.boton2.state(["!disabled"])
        else:
            self.boton2.state(["disabled"])


if __name__ == "__main__":
    aplicacion1 = Aplicacion()