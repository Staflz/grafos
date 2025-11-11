"""
Módulo para la interfaz gráfica del manejo de grafos
Contiene la clase GrafoApp para la interfaz de usuario con tkinter
"""
import tkinter as tk
from tkinter import messagebox, scrolledtext
from models import Vertice, Arista
from core import *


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
    
    def actualizar_textos(self):
        """Actualiza los textos de las matrices y definición"""
        self.matriz_ad = genera_adyacencia(self.vertices, self.aristas)
        self.matriz_in = genera_incidencia(self.vertices, self.aristas)
        
        # Actualizar definición
        self.text_definicion.config(state='normal')
        self.text_definicion.delete(1.0, tk.END)
        self.text_definicion.insert(1.0, definicion(self.vertices, self.aristas))
        self.text_definicion.config(state='disabled')
        
        # Actualizar adyacencia
        self.text_adyacencia.config(state='normal')
        self.text_adyacencia.delete(1.0, tk.END)
        self.text_adyacencia.insert(1.0, muestra_ad(self.matriz_ad, self.vertices))
        self.text_adyacencia.config(state='disabled')
        
        # Actualizar incidencia
        self.text_incidencia.config(state='normal')
        self.text_incidencia.delete(1.0, tk.END)
        self.text_incidencia.insert(1.0, muestra_in(self.matriz_in, self.aristas, self.vertices))
        self.text_incidencia.config(state='disabled')
    
    def canvas_click_izquierdo(self, event):
        """Maneja el click izquierdo del mouse (crear/eliminar vértice)"""
        x, y = event.x, event.y
        self.vertice_selec1 = None
        
        v_existente = busca_vertice(self.vertices, x, y)
        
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
                eliminar_vertice(self.vertices, self.aristas, v_existente)
        
        self.actualizar_textos()
        pinta_grafo(self.canvas, self.vertices, self.aristas, '#00C4FF', '#969696')
    
    def canvas_click_derecho(self, event):
        """Maneja el click derecho del mouse (crear/eliminar arista)"""
        x, y = event.x, event.y
        v = busca_vertice(self.vertices, x, y)
        
        if v is not None:
            if self.vertice_selec1 is None:
                self.vertice_selec1 = v
            elif self.vertice_selec2 is None and v != self.vertice_selec1:
                self.vertice_selec2 = v
                
                if not busca_arista(self.aristas, self.vertice_selec1, self.vertice_selec2):
                    # Crear nueva arista
                    a = Arista(self.vertice_selec1, self.vertice_selec2)
                    self.aristas.append(a)
                else:
                    # Preguntar si eliminar
                    a_temp = Arista(self.vertice_selec1, self.vertice_selec2)
                    respuesta = messagebox.askyesno(
                        "Editar Grafo",
                        f"La arista {a_temp.get_nombre_a()} ya existe, ¿Desea eliminarla?"
                    )
                    if respuesta:
                        idx = busca_indice_arista(self.aristas, a_temp.get_nombre_a())
                        if idx != -1:
                            self.aristas.pop(idx)
                
                self.actualizar_textos()
                pinta_grafo(self.canvas, self.vertices, self.aristas, '#00C4FF', '#969696')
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