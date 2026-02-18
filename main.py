from collections import deque

def busqueda_jarras():
    # Capacidades de las jarras: [12, 8, 3]
    capacidades = [12, 8, 3]
    estado_inicial = (0, 0, 0)
    
    # Cola para BFS: (estado, camino)
    cola = deque([(estado_inicial, [])])
    
    # Conjunto para estados visitados
    visitados = set([estado_inicial])
    
    while cola:
        estado, camino = cola.popleft()
        a, b, c = estado
        
        # Verificar si es estado objetivo (cualquier jarra con 1 galón)
        if 1 in estado:
            print(f"¡Solución encontrada en {len(camino)} movimientos!")
            print("Secuencia de movimientos:")
            for i, mov in enumerate(camino, 1):
                print(f"{i}. {mov}")
            print(f"Estado final: {estado}")
            return True
        
        # Generar todos los posibles movimientos
        movimientos = []
        
        # 1. Llenar jarras desde el grifo
        if a < capacidades[0]:
            movimientos.append(("Llenar jarra de 12", (capacidades[0], b, c)))
        if b < capacidades[1]:
            movimientos.append(("Llenar jarra de 8", (a, capacidades[1], c)))
        if c < capacidades[2]:
            movimientos.append(("Llenar jarra de 3", (a, b, capacidades[2])))
        
        # 2. Vaciar jarras al suelo
        if a > 0:
            movimientos.append(("Vaciar jarra de 12", (0, b, c)))
        if b > 0:
            movimientos.append(("Vaciar jarra de 8", (a, 0, c)))
        if c > 0:
            movimientos.append(("Vaciar jarra de 3", (a, b, 0)))
        
        # 3. Verter de una jarra a otra
        # 12 -> 8
        if a > 0 and b < capacidades[1]:
            p = min(a, capacidades[1] - b)
            movimientos.append((f"Verter 12→8 ({p} gal)", (a - p, b + p, c)))
        
        # 12 -> 3
        if a > 0 and c < capacidades[2]:
            p = min(a, capacidades[2] - c)
            movimientos.append((f"Verter 12→3 ({p} gal)", (a - p, b, c + p)))
        
        # 8 -> 12
        if b > 0 and a < capacidades[0]:
            p = min(b, capacidades[0] - a)
            movimientos.append((f"Verter 8→12 ({p} gal)", (a + p, b - p, c)))
        
        # 8 -> 3
        if b > 0 and c < capacidades[2]:
            p = min(b, capacidades[2] - c)
            movimientos.append((f"Verter 8→3 ({p} gal)", (a, b - p, c + p)))
        
        # 3 -> 12
        if c > 0 and a < capacidades[0]:
            p = min(c, capacidades[0] - a)
            movimientos.append((f"Verter 3→12 ({p} gal)", (a + p, b, c - p)))
        
        # 3 -> 8
        if c > 0 and b < capacidades[1]:
            p = min(c, capacidades[1] - b)
            movimientos.append((f"Verter 3→8 ({p} gal)", (a, b + p, c - p)))
        
        # Agregar movimientos no visitados a la cola
        for nombre, nuevo_estado in movimientos:
            if nuevo_estado not in visitados:
                visitados.add(nuevo_estado)
                nuevo_camino = camino + [f"{nombre} → {nuevo_estado}"]
                cola.append((nuevo_estado, nuevo_camino))
    
    print("No se encontró solución")
    return False

# Ejecutar la búsqueda
if __name__ == "__main__":
    busqueda_jarras()
