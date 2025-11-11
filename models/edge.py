"""
Módulo para la clase Arista
Representa una arista del grafo con sus propiedades y métodos de dibujo
"""


class Arista:
    """Clase que representa una arista del grafo"""
    
    def __init__(self, v1, v2):
        self.v1 = v1
        self.v2 = v2
        self.nombre_a = v1.get_nombre_v() + v2.get_nombre_v()
    
    def pinta_arista(self, canvas, color):
        """Dibuja la arista en el canvas"""
        canvas.create_line(
            self.v1.get_x(), self.v1.get_y(),
            self.v2.get_x(), self.v2.get_y(),
            fill=color, width=3
        )
    
    def get_v1(self):
        return self.v1
    
    def get_v2(self):
        return self.v2
    
    def get_nombre_a(self):
        return self.nombre_a