"""
Módulo con funciones para manejo de lógica de grafos
Contiene funciones para búsquedas, generación de matrices y operaciones de grafo
"""


def busca_indice_vertice(vertices, nom_v):
    """Busca el índice de un vértice por su nombre"""
    for i, v in enumerate(vertices):
        if v.get_nombre_v() == nom_v:
            return i
    return -1


def busca_indice_arista(aristas, nom_a):
    """Busca el índice de una arista por su nombre (o inverso)"""
    invertida = nom_a[::-1]
    for i, a in enumerate(aristas):
        if a.get_nombre_a() == nom_a or a.get_nombre_a() == invertida:
            return i
    return -1


def busca_vertice(vertices, xx, yy):
    """Busca un vértice en las coordenadas dadas"""
    from models.vertex import Vertice
    radio = Vertice.get_d()
    for v in vertices:
        x = v.get_x()
        y = v.get_y()
        if (xx > (x - radio) and xx < (x + radio) and
            yy > (y - radio) and yy < (y + radio)):
            return v
    return None


def busca_arista(aristas, v1, v2):
    """Verifica si existe una arista entre dos vértices"""
    for a in aristas:
        if ((a.get_v1() == v1 and a.get_v2() == v2) or
            (a.get_v2() == v1 and a.get_v1() == v2)):
            return True
    return False


def genera_adyacencia(vertices, aristas):
    """Genera la matriz de adyacencia"""
    n = len(vertices)
    m = [[0 for _ in range(n)] for _ in range(n)]
    
    if aristas:
        for a in aristas:
            x = busca_indice_vertice(vertices, a.get_v1().get_nombre_v())
            y = busca_indice_vertice(vertices, a.get_v2().get_nombre_v())
            m[x][y] = 1
            m[y][x] = 1
    return m


def genera_incidencia(vertices, aristas):
    """Genera la matriz de incidencia"""
    n = len(vertices)
    m_aristas = len(aristas)
    m = [[0 for _ in range(m_aristas)] for _ in range(n)]
    
    if aristas:
        for i, a in enumerate(aristas):
            x = busca_indice_vertice(vertices, a.get_v1().get_nombre_v())
            y = busca_indice_vertice(vertices, a.get_v2().get_nombre_v())
            m[x][i] = 1
            m[y][i] = 1
    return m


def muestra_ad(m, vertices):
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


def muestra_in(m, aristas, vertices):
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


def definicion(vertices, aristas):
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


def pinta_grafo(canvas, vertices, aristas, color_v, color_a):
    """Dibuja el grafo completo"""
    canvas.delete("all")
    # Primero las aristas
    for a in aristas:
        a.pinta_arista(canvas, color_a)
    # Luego los vértices
    for v in vertices:
        v.pinta_vertice(canvas, color_v)


def eliminar_vertice(vertices, aristas, v_existente):
    """Elimina un vértice y todas sus aristas conectadas"""
    # Eliminar aristas conectadas
    i = 0
    while i < len(aristas):
        a = aristas[i]
        if (a.get_v1().get_nombre_v() == v_existente.get_nombre_v() or
            a.get_v2().get_nombre_v() == v_existente.get_nombre_v()):
            idx = busca_indice_arista(aristas, a.get_nombre_a())
            if idx != -1:
                aristas.pop(idx)
                i -= 1
        i += 1
    
    # Eliminar vértice
    idx = busca_indice_vertice(vertices, v_existente.get_nombre_v())
    if idx != -1:
        vertices.pop(idx)