# Grafo App - Aplicación de Grafos Modulada

## Descripción General

Esta aplicación permite crear, visualizar y analizar grafos de manera interactiva mediante una interfaz gráfica. Los grafos se representan mediante vértices y aristas, y la aplicación genera automáticamente matrices de adyacencia e incidencia, así como la definición formal del grafo.

## Estructura de Paquetes

El código ha sido reorganizado en un estructura de paquetes Python profesional con separación clara de responsabilidades:

```
grafo_app/
├── main.py              # Punto de entrada
├── README.md            # Documentación
├── models/              # Paquete de modelos de datos
│   ├── __init__.py      # Exporter Vertice y Arista
│   ├── vertex.py        # Clase Vertice
│   └── edge.py          # Clase Arista
├── core/                # Paquete de lógica de grafos
│   ├── __init__.py      # Exporter todas las funciones
│   └── graph_functions.py  # Funciones de lógica de grafos
└── ui/                  # Paquete de interfaz gráfica
    ├── __init__.py      # Exporter GrafoApp
    └── ui.py            # Interfaz gráfica con tkinter
```

## Arquitectura y Patrón de Diseño

La aplicación sigue el patrón **Model-View-Controller (MVC)** con paquetes Python:

- **Model (Modelo)**: `models/` y `core/`
  - `models/`: Contiene las clases de datos (`Vertice`, `Arista`)
  - `core/`: Contiene toda la lógica algorítmica independiente de la UI
  - Completamente independientes de tkinter

- **View (Vista)**: tkinter en `ui/`
  - Muestra la información al usuario
  - Maneja la interacción con el usuario

- **Controller (Controlador)**: `GrafoApp` en `ui/ui.py`
  - Coordina entre el modelo y la vista
  - Maneja eventos de usuario
  - Actualiza la interfaz

## Cómo se Conecta el Código

### Importaciones y Dependencias

#### 1. `models/__init__.py` - Exportación de modelos
```python
from .vertex import Vertice
from .edge import Arista
__all__ = ['Vertice', 'Arista']
```

#### 2. `core/__init__.py` - Exportación de funciones
```python
from .graph_functions import *
__all__ = [
    'busca_indice_vertice', 'busca_indice_arista', 'busca_vertice', 'busca_arista',
    'genera_adyacencia', 'genera_incidencia', 'muestra_ad', 'muestra_in',
    'definicion', 'pinta_grafo', 'eliminar_vertice'
]
```

#### 3. `ui/__init__.py` - Exportación de interfaz
```python
from .ui import GrafoApp
__all__ = ['GrafoApp']
```

### Flujo de Ejecución Principal

1. **`main.py`** - Punto de entrada único:
   ```python
   import tkinter as tk
   from ui import GrafoApp
   
   def main():
       root = tk.Tk()
       app = GrafoApp(root)
       root.mainloop()
   ```

2. **`ui/ui.py`** - Controlador principal:
   ```python
   import tkinter as tk
   from tkinter import messagebox, scrolledtext
   from models import Vertice, Arista
   from core import *
   ```

3. **`core/graph_functions.py`** - Lógica central:
   ```python
   def busca_vertice(vertices, xx, yy):
       from models.vertex import Vertice  # Import local para evitar ciclos
       radio = Vertice.get_d()
       # ... resto de la función
   ```

### Ventajas de la Estructura de Paquetes

#### 1. **Gestión de Dependencias**
- Importaciones explícitas a través de `__init__.py`
- Control granular de qué se exporta (`__all__`)
- Evita importaciones circulares con imports locales

#### 2. **Namespace Organizado**
```python
# En lugar de:
from vertex import Vertice
from edge import Arista
from graph_functions import genera_adyacencia

# Ahora podemos hacer:
from models import Vertice, Arista
from core import genera_adyacencia
```

#### 3. **Escalabilidad**
- Fácil agregar nuevos módulos a cada paquete
- Fácil crear submódulos (ej: `core/algorithms/`)
- Mantiene el namespace global limpio

## Módulos y Funcionalidades Principales

### 1. `models/vertex.py` - Clase Vertice

**Propósito**: Representa un vértice del grafo con coordenadas y nombre.

**Campos principales**:
- `x, y`: Coordenadas en el canvas
- `nombre_v`: Nombre del vértice (A, B, C, ...)
- `d`: Diámetro constante para el dibujo (estático)

**Métodos clave**:
- `pinta_vertice(canvas, color)`: Dibuja el vértice en el canvas
- `get_x()`, `get_y()`, `get_nombre_v()`: Getters para acceso a datos
- `get_d()`: Método estático para obtener el diámetro

### 2. `models/edge.py` - Clase Arista

**Propósito**: Representa una arista entre dos vértices.

**Campos principales**:
- `v1, v2`: Referencias a los vértices conectados
- `nombre_a`: Nombre de la arista (ej: "AB")

**Métodos clave**:
- `pinta_arista(canvas, color)`: Dibuja la arista en el canvas
- `get_v1()`, `get_v2()`, `get_nombre_a()`: Getters

### 3. `core/graph_functions.py` - Funciones de Lógica

**Propósito**: Contiene toda la lógica algorítmica del grafo, independiente de la visualización.

**Funciones principales**:

#### Funciones de Búsqueda
```python
busca_indice_vertice(vertices, nom_v)     # Busca vértice por nombre
busca_indice_arista(aristas, nom_a)       # Busca arista por nombre
busca_vertice(vertices, xx, yy)           # Busca vértice en coordenadas
busca_arista(aristas, v1, v2)             # Verifica existencia de arista
```

#### Generación de Matrices
```python
genera_adyacencia(vertices, aristas)      # Crea matriz de adyacencia
genera_incidencia(vertices, aristas)      # Crea matriz de incidencia
```

#### Formateo y Visualización
```python
muestra_ad(matriz, vertices)              # Formatea matriz de adyacencia
muestra_in(matriz, aristas, vertices)     # Formatea matriz de incidencia
definicion(vertices, aristas)             # Genera definición formal
pinta_grafo(canvas, vertices, aristas)    # Dibuja el grafo completo
eliminar_vertice(vertices, aristas, v)    # Elimina vértice y sus aristas
```

### 4. `ui/ui.py` - Interfaz Gráfica

**Propósito**: Maneja toda la interfaz de usuario con tkinter.

**Clase principal**: `GrafoApp`

**Variables de estado**:
```python
self.vertices = []        # Lista de vértices del grafo
self.aristas = []         # Lista de aristas del grafo
self.vertice_selec1 = None   # Primer vértice seleccionado
self.vertice_selec2 = None   # Segundo vértice seleccionado
self.cuenta_v = 0        # Contador para nombres de vértices
```

**Eventos de usuario principales**:

#### Click Izquierdo - Vértices
```python
canvas_click_izquierdo(self, event):
    # 1. Obtiene coordenadas del click
    # 2. Busca si existe un vértice en esas coordenadas
    # 3. Si no existe: crea nuevo vértice (A, B, C...)
    # 4. Si existe: pregunta si eliminar
    # 5. Actualiza matrices y redibuja
```

#### Click Derecho - Aristas
```python
canvas_click_derecho(self, event):
    # 1. Obtiene vértice clickeado
    # 2. Selección de dos vértices:
    #    - Primer click: selecciona vértice 1
    #    - Segundo click: selecciona vértice 2
    # 3. Si existe arista: pregunta si eliminar
    # 4. Si no existe: crea nueva arista
    # 5. Actualiza matrices y redibuja
```

## Ejecución de la Aplicación

### Cómo Ejecutar
```bash
python main.py
```

### Comportamiento Esperado
1. Se abre ventana de 1000x700 píxeles
2. Panel izquierdo: canvas blanco para dibujar
3. Panel derecho: información del grafo
4. Instrucciones en la parte inferior derecha

### Interacción del Usuario
- **Click izquierdo**: Crear/eliminar vértices
- **Click derecho**: Crear/eliminar aristas (requiere 2 clicks)
- **Botón "Reiniciar"**: Limpia todo el grafo
- **Botón "Salir"**: Cierra la aplicación

## Casos de Uso Principales

### 1. Crear un Grafo Simple
```
1. Click izquierdo en canvas → aparece vértice "A"
2. Click izquierdo en otra posición → aparece vértice "B"
3. Click derecho en "A", luego en "B" → se crea arista "AB"
4. Las matrices se actualizan automáticamente
```

### 2. Eliminar Elementos
```
Para vértice:
1. Click izquierdo en vértice existente
2. Confirmar eliminación en el diálogo
3. Se elimina también todas las aristas conectadas

Para arista:
1. Click derecho en primer vértice
2. Click derecho en segundo vértice de arista existente
3. Confirmar eliminación en el diálogo
```

### 3. Ver Matrices
```
- Matriz de Adyacencia: Muestra 1 donde hay conexión, 0 donde no
- Matriz de Incidencia: Muestra 1 donde vértice está en arista
- Definición: Muestra V = {A, B, C...} y A = {AB, AC...}
```

## Ventajas de la Modularización con Paquetes

### 1. **Reutilización**
- Las funciones de core pueden usarse en otros proyectos
- Las clases de models pueden reutilizarse
- La UI puede reemplazarse fácilmente

### 2. **Mantenibilidad**
- Cambios en UI no afectan la lógica
- Cambios en lógica no requieren modificar UI
- Testing independiente por paquete

### 3. **Escalabilidad**
- Fácil agregar nuevos algoritmos de grafos en `core/`
- Fácil cambiar la interfaz (ej: web en lugar de tkinter)
- Fácil agregar nuevos tipos de datos en `models/`

### 4. **Organización Profesional**
- Estructura estándar de paquetes Python
- Namespaces claros y organizados
- Separación explícita de responsabilidades

### 5. **Instalación y Distribución**
- Estructura lista para pip install
- Fácil crear setup.py para distribución
- Metadatos organizados por paquete

## Extensiones Futuras Posibles

### 1. **Nuevos Paquetes**
```
core/
├── algorithms/          # Algoritmos avanzados
│   ├── __init__.py
│   ├── dijkstra.py
│   ├── bfs.py
│   └── dfs.py
├── io/                  # Entrada/salida
│   ├── __init__.py
│   ├── save.py
│   └── load.py
└── visualization/       # Múltiples visualizaciones
    ├── __init__.py
    ├── matplotlib_viz.py
    └── networkx_viz.py

models/
├── weighted.py          # Para grafos ponderados
├── directed.py          # Para grafos dirigidos
└── multigraph.py        # Para multigrafos
```

### 2. **API REST**
```
api/
├── __init__.py
├── app.py               # Flask/FastAPI app
├── routes/              # Endpoints
│   ├── __init__.py
│   ├── vertices.py
│   ├── edges.py
│   └── matrices.py
```

Esta estructura modular profesional proporciona una base sólida para cualquier extensión futura del sistema, manteniendo la organización y facilitando el mantenimiento.