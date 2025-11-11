import tkinter as tk
from tkinter import messagebox, simpledialog, scrolledtext
import math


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


class Arista:
    """Clase que representa una arista del grafo"""
    
    def __init__(self, v1, v2, peso=None):
        self.v1 = v1
        self.v2 = v2
        self.peso = peso
        self.nombre_a = v1.get_nombre_v() + v2.get_nombre_v()
    
    def pinta_arista(self, canvas, color):
        """Dibuja la arista en el canvas"""
        canvas.create_line(
            self.v1.get_x(), self.v1.get_y(),
            self.v2.get_x(), self.v2.get_y(),
            fill=color, width=3
        )
        
        # Si tiene peso, dibujarlo en el centro
        if self.peso is not None:
            centro_x = (self.v1.get_x() + self.v2.get_x()) // 2
            centro_y = (self.v1.get_y() + self.v2.get_y()) // 2
            canvas.create_text(
                centro_x, centro_y,
                text=f"[{self.peso}]",
                fill='black',
                font=('Arial', 9, 'bold'),
                background='white'
            )
    
    def get_v1(self):
        return self.v1
    
    def get_v2(self):
        return self.v2
    
    def get_peso(self):
        return self.peso
    
    def get_nombre_a(self):
        return self.nombre_a


class GrafoApp:
    """Aplicación principal para manejo de grafos"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Grafos - Definición, Adyacencia e Incidencia")
        self.root.geometry("1000x700")
        
        # Variables del grafo
        self.vertices = []
        self.aristas = []
        self.matriz_ad = None
        self.matriz_in = None
        self.vertice_selec1 = None
        self.vertice_selec2 = None
        self.cuenta_v = 0
        self.modo_ponderado = False
        
        self.setup_ui()
    
    def setup_ui(self):
        """Configura la interfaz de usuario"""
        # Frame principal
        main_frame = tk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Frame izquierdo para el canvas
        left_frame = tk.Frame(main_frame, relief=tk.RIDGE, borderwidth=2)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))
        
        # Título del canvas
        tk.Label(left_frame, text="Grafo", font=('Arial', 12, 'bold')).pack()
        
        # Canvas para dibujar el grafo
        self.canvas = tk.Canvas(left_frame, bg='white', width=500, height=500)
        self.canvas.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        self.canvas.bind('<Button-1>', self.canvas_click_izquierdo)
        self.canvas.bind('<Button-3>', self.canvas_click_derecho)
        
        # Frame derecho para información
        right_frame = tk.Frame(main_frame)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Definición del grafo
        tk.Label(right_frame, text="Definición del Grafo", 
                font=('Arial', 10, 'bold')).pack(pady=(0, 5))
        self.text_definicion = scrolledtext.ScrolledText(
            right_frame, height=4, width=40, state='disabled',
            font=('Arial', 9)
        )
        self.text_definicion.pack(fill=tk.X, padx=5)
        
        # Matriz de adyacencia
        tk.Label(right_frame, text="Matriz de Adyacencia", 
                font=('Arial', 10, 'bold')).pack(pady=(10, 5))
        self.text_adyacencia = scrolledtext.ScrolledText(
            right_frame, height=10, width=40, state='disabled',
            font=('Courier', 9)
        )
        self.text_adyacencia.pack(fill=tk.BOTH, expand=True, padx=5)
        
        # Matriz de incidencia
        tk.Label(right_frame, text="Matriz de Incidencia", 
                font=('Arial', 10, 'bold')).pack(pady=(10, 5))
        self.text_incidencia = scrolledtext.ScrolledText(
            right_frame, height=10, width=40, state='disabled',
            font=('Courier', 9)
        )
        self.text_incidencia.pack(fill=tk.BOTH, expand=True, padx=5)
        
        # Frame de botones
        button_frame = tk.Frame(right_frame)
        button_frame.pack(pady=10)
        
        # Checkbox para modo ponderado
        self.var_ponderado = tk.BooleanVar()
        tk.Checkbutton(
            button_frame, text="Grafo Ponderado",
            variable=self.var_ponderado,
            command=self.toggle_ponderado
        ).pack(side=tk.LEFT, padx=5)
        
        # Botón reiniciar
        tk.Button(
            button_frame, text="Reiniciar Grafo",
            command=self.reiniciar_grafo,
            bg='#4CAF50', fg='white', font=('Arial', 10, 'bold')
        ).pack(side=tk.LEFT, padx=5)
        
        # Botón salir
        tk.Button(
            button_frame, text="Salir",
            command=self.root.quit,
            bg='#f44336', fg='white', font=('Arial', 10, 'bold')
        ).pack(side=tk.LEFT, padx=5)
        
        # Instrucciones
        instrucciones = (
            "INSTRUCCIONES:\n"
            "• Click izquierdo: Crear/Eliminar vértice\n"
            "• Click derecho: Seleccionar 2 vértices para crear/eliminar arista\n"
            "• Los vértices se nombran de A a Z"
        )
        tk.Label(right_frame, text=instrucciones, 
                justify=tk.LEFT, font=('Arial', 8)).pack(pady=10)
    
    def toggle_ponderado(self):
        """Activa/desactiva el modo ponderado"""
        self.modo_ponderado = self.var_ponderado.get()
        if self.modo_ponderado and self.aristas:
            # Convertir aristas existentes a ponderadas
            messagebox.showinfo(
                "Modo Ponderado",
                "Modo ponderado activado. Las nuevas aristas tendrán peso."
            )
    
    def busca_indice_vertice(self, vertices, nom_v):
        """Busca el índice de un vértice por su nombre"""
        for i, v in enumerate(vertices):
            if v.get_nombre_v() == nom_v:
                return i
        return -1
    
    def busca_indice_arista(self, aristas, nom_a):
        """Busca el índice de una arista por su nombre (o inverso)"""
        invertida = nom_a[::-1]
        for i, a in enumerate(aristas):
            if a.get_nombre_a() == nom_a or a.get_nombre_a() == invertida:
                return i
        return -1
    
    def busca_vertice(self, vertices, xx, yy):
        """Busca un vértice en las coordenadas dadas"""
        radio = Vertice.get_d()
        for v in vertices:
            x = v.get_x()
            y = v.get_y()
            if (xx > (x - radio) and xx < (x + radio) and 
                yy > (y - radio) and yy < (y + radio)):
                return v
        return None
    
    def busca_arista(self, aristas, v1, v2):
        """Verifica si existe una arista entre dos vértices"""
        for a in aristas:
            if ((a.get_v1() == v1 and a.get_v2() == v2) or
                (a.get_v2() == v1 and a.get_v1() == v2)):
                return True
        return False
    
    def genera_adyacencia(self, vertices, aristas):
        """Genera la matriz de adyacencia"""
        n = len(vertices)
        m = [[0 for _ in range(n)] for _ in range(n)]
        
        if aristas:
            for a in aristas:
                x = self.busca_indice_vertice(vertices, a.get_v1().get_nombre_v())
                y = self.busca_indice_vertice(vertices, a.get_v2().get_nombre_v())
                if self.modo_ponderado and a.get_peso() is not None:
                    m[x][y] = a.get_peso()
                    m[y][x] = a.get_peso()
                else:
                    m[x][y] = 1
                    m[y][x] = 1
        return m
    
    def genera_incidencia(self, vertices, aristas):
        """Genera la matriz de incidencia"""
        n = len(vertices)
        m_aristas = len(aristas)
        m = [[0 for _ in range(m_aristas)] for _ in range(n)]
        
        if aristas:
            for i, a in enumerate(aristas):
                x = self.busca_indice_vertice(vertices, a.get_v1().get_nombre_v())
                y = self.busca_indice_vertice(vertices, a.get_v2().get_nombre_v())
                if self.modo_ponderado and a.get_peso() is not None:
                    m[x][i] = a.get_peso()
                    m[y][i] = a.get_peso()
                else:
                    m[x][i] = 1
                    m[y][i] = 1
        return m
    
    def muestra_ad(self, m, vertices):
        """Genera el texto de la matriz de adyacencia"""
        if not vertices:
            return ""
        
        cadena = "\t"
        for v in vertices:
            cadena += v.get_nombre_v() + "\t"
        cadena += "\n"
        
        for i, v in enumerate(vertices):
            cadena += v.get_nombre_v() + "\t"
            for j in range(len(vertices)):
                cadena += str(m[i][j]) + "\t"
            cadena += "\n"
        return cadena
    
    def muestra_in(self, m, aristas, vertices):
        """Genera el texto de la matriz de incidencia"""
        if not vertices:
            return ""
        
        cadena = "\t"
        if aristas:
            for a in aristas:
                cadena += a.get_nombre_a() + "\t"
        cadena += "\n"
        
        for i, v in enumerate(vertices):
            cadena += v.get_nombre_v() + "\t"
            for j in range(len(aristas)):
                cadena += str(m[i][j]) + "\t"
            cadena += "\n"
        return cadena
    
    def definicion(self, vertices, aristas):
        """Genera la definición del grafo"""
        cadena = "V = { "
        if vertices:
            for i in range(len(vertices) - 1):
                cadena += vertices[i].get_nombre_v() + ", "
            cadena += vertices[-1].get_nombre_v()
        cadena += " }\nA = { "
        if aristas:
            for i in range(len(aristas) - 1):
                cadena += aristas[i].get_nombre_a() + ", "
            cadena += aristas[-1].get_nombre_a()
        cadena += " }"
        return cadena
    
    def pinta_grafo(self, vertices, aristas, color_v, color_a):
        """Dibuja el grafo completo"""
        self.canvas.delete("all")
        # Primero las aristas
        for a in aristas:
            a.pinta_arista(self.canvas, color_a)
        # Luego los vértices
        for v in vertices:
            v.pinta_vertice(self.canvas, color_v)
    
    def actualizar_textos(self):
        """Actualiza los textos de las matrices y definición"""
        self.matriz_ad = self.genera_adyacencia(self.vertices, self.aristas)
        self.matriz_in = self.genera_incidencia(self.vertices, self.aristas)
        
        # Actualizar definición
        self.text_definicion.config(state='normal')
        self.text_definicion.delete(1.0, tk.END)
        self.text_definicion.insert(1.0, self.definicion(self.vertices, self.aristas))
        self.text_definicion.config(state='disabled')
        
        # Actualizar adyacencia
        self.text_adyacencia.config(state='normal')
        self.text_adyacencia.delete(1.0, tk.END)
        self.text_adyacencia.insert(1.0, self.muestra_ad(self.matriz_ad, self.vertices))
        self.text_adyacencia.config(state='disabled')
        
        # Actualizar incidencia
        self.text_incidencia.config(state='normal')
        self.text_incidencia.delete(1.0, tk.END)
        self.text_incidencia.insert(1.0, self.muestra_in(self.matriz_in, self.aristas, self.vertices))
        self.text_incidencia.config(state='disabled')
    
    def canvas_click_izquierdo(self, event):
        """Maneja el click izquierdo del mouse (crear/eliminar vértice)"""
        x, y = event.x, event.y
        self.vertice_selec1 = None
        
        v_existente = self.busca_vertice(self.vertices, x, y)
        
        if v_existente is None:
            # Crear nuevo vértice
            if self.cuenta_v + 65 < 91:  # A-Z
                v = Vertice(x, y, self.cuenta_v)
                self.vertices.append(v)
                self.cuenta_v += 1
            else:
                messagebox.showwarning("Límite", "Vértices A - Z")
        else:
            # Preguntar si eliminar
            respuesta = messagebox.askyesno(
                "Editar Grafo",
                f"El vértice {v_existente.get_nombre_v()} ya existe, ¿Desea eliminarlo?"
            )
            if respuesta:
                # Eliminar aristas conectadas
                i = 0
                while i < len(self.aristas):
                    a = self.aristas[i]
                    if (a.get_v1().get_nombre_v() == v_existente.get_nombre_v() or
                        a.get_v2().get_nombre_v() == v_existente.get_nombre_v()):
                        idx = self.busca_indice_arista(self.aristas, a.get_nombre_a())
                        if idx != -1:
                            self.aristas.pop(idx)
                            i -= 1
                    i += 1
                
                # Eliminar vértice
                idx = self.busca_indice_vertice(self.vertices, v_existente.get_nombre_v())
                if idx != -1:
                    self.vertices.pop(idx)
        
        self.actualizar_textos()
        self.pinta_grafo(self.vertices, self.aristas, '#00C4FF', '#969696')
    
    def canvas_click_derecho(self, event):
        """Maneja el click derecho del mouse (crear/eliminar arista)"""
        x, y = event.x, event.y
        v = self.busca_vertice(self.vertices, x, y)
        
        if v is not None:
            if self.vertice_selec1 is None:
                self.vertice_selec1 = v
            elif self.vertice_selec2 is None and v != self.vertice_selec1:
                self.vertice_selec2 = v
                
                if not self.busca_arista(self.aristas, self.vertice_selec1, self.vertice_selec2):
                    # Crear nueva arista
                    peso = None
                    if self.modo_ponderado:
                        peso_str = simpledialog.askstring(
                            "Ponderación",
                            "Ingrese el peso de la arista:",
                            parent=self.root
                        )
                        if peso_str:
                            try:
                                peso = int(peso_str)
                                if peso <= 0:
                                    messagebox.showerror("Error", "Peso no válido, peso > 0")
                                    self.vertice_selec1 = None
                                    self.vertice_selec2 = None
                                    return
                            except ValueError:
                                messagebox.showerror("Error", "Dato no válido, se debe ingresar un número")
                                self.vertice_selec1 = None
                                self.vertice_selec2 = None
                                return
                        else:
                            messagebox.showwarning("Advertencia", "Se debe ingresar un peso")
                            self.vertice_selec1 = None
                            self.vertice_selec2 = None
                            return
                    
                    a = Arista(self.vertice_selec1, self.vertice_selec2, peso)
                    self.aristas.append(a)
                else:
                    # Preguntar si eliminar
                    a_temp = Arista(self.vertice_selec1, self.vertice_selec2)
                    respuesta = messagebox.askyesno(
                        "Editar Grafo",
                        f"La arista {a_temp.get_nombre_a()} ya existe, ¿Desea eliminarla?"
                    )
                    if respuesta:
                        idx = self.busca_indice_arista(self.aristas, a_temp.get_nombre_a())
                        if idx != -1:
                            self.aristas.pop(idx)
                
                self.actualizar_textos()
                self.pinta_grafo(self.vertices, self.aristas, '#00C4FF', '#969696')
                self.vertice_selec1 = None
                self.vertice_selec2 = None
    
    def reiniciar_grafo(self):
        """Reinicia el grafo completamente"""
        self.vertices = []
        self.aristas = []
        self.matriz_ad = None
        self.matriz_in = None
        self.vertice_selec1 = None
        self.vertice_selec2 = None
        self.cuenta_v = 0
        
        self.canvas.delete("all")
        self.actualizar_textos()


def main():
    root = tk.Tk()
    app = GrafoApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()