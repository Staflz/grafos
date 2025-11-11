"""
Módulo para la clase Vertice
Representa un vértice del grafo con sus propiedades y métodos de dibujo
"""


class Vertice:
    """Clase que representa un vértice del grafo"""
    d = 20  # Diámetro del vértice
    
    def __init__(self, x, y, i):
        self.x = x
        self.y = y
        self.nombre_v = chr(65 + i)  # A, B, C, ...
    
    def pinta_vertice(self, canvas, color):
        """Dibuja el vértice en el canvas"""
        radio = self.d // 2
        canvas.create_oval(
            self.x - radio, self.y - radio,
            self.x + radio, self.y + radio,
            fill=color, outline='black', width=2
        )
        canvas.create_text(
            self.x, self.y,
            text=self.nombre_v,
            fill='black',
            font=('Arial', 10, 'bold')
        )
    
    def get_x(self):
        return self.x
    
    def get_y(self):
        return self.y
    
    def get_nombre_v(self):
        return self.nombre_v
    
    @staticmethod
    def get_d():
        return Vertice.d