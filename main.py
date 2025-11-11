"""
Punto de entrada principal para la aplicación de grafos
Combina la lógica de grafos con la interfaz gráfica tkinter
"""

import tkinter as tk
from ui import GrafoApp


def main():
    """Función principal que inicia la aplicación"""
    root = tk.Tk()
    app = GrafoApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()