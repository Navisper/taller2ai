from collections import deque

def busqueda_jarras():
    capacidades = [12, 8, 3]
    estado_inicial = (0, 0, 0)
    cola = deque([(estado_inicial, [])])
    visitados = {estado_inicial: 0}
    soluciones = []

    # Buscamos rutas
    while cola and len(soluciones) < 5:
        estado, camino = cola.popleft()
        
        if 1 in estado:
            soluciones.append(camino)
            continue 
        
        a, b, c = estado
        movimientos = []
        
        # 1. Llenar / 2. Vaciar / 3. Verter
        # (Lógica simplificada para brevedad, igual a la anterior)
        if a < capacidades[0]: movimientos.append(("Llenar 12", (capacidades[0], b, c)))
        if b < capacidades[1]: movimientos.append(("Llenar 8", (a, capacidades[1], c)))
        if c < capacidades[2]: movimientos.append(("Llenar 3", (a, b, capacidades[2])))
        if a > 0: movimientos.append(("Vaciar 12", (0, b, c)))
        if b > 0: movimientos.append(("Vaciar 8", (a, 0, c)))
        if c > 0: movimientos.append(("Vaciar 3", (a, b, 0)))
        
        pours = [(0,1), (0,2), (1,0), (1,2), (2,0), (2,1)]
        for i, j in pours:
            if estado[i] > 0 and estado[j] < capacidades[j]:
                p = min(estado[i], capacidades[j] - estado[j])
                nuevo = list(estado)
                nuevo[i] -= p
                nuevo[j] += p
                movimientos.append((f"Verter {capacidades[i]}->{capacidades[j]}", tuple(nuevo)))

        for nombre, nuevo_estado in movimientos:
            nuevo_camino = camino + [f"{nombre} {nuevo_estado}"]
            if nuevo_estado not in visitados or len(nuevo_camino) <= visitados[nuevo_estado]:
                visitados[nuevo_estado] = len(nuevo_camino)
                cola.append((nuevo_estado, nuevo_camino))

    # --- REPRESENTACIÓN EN ÁRBOL ---
    print("ESTRUCTURA DE ÁRBOL DE LAS 5 RUTAS ENCONTRADAS")
    print(f"RAÍZ: {estado_inicial}")
    print("  │")

    for i, ruta in enumerate(soluciones, 1):
        prefijo = "  ├── " if i < len(soluciones) else "  └── "
        print(f"{prefijo}RUTA #{i} ({len(ruta)} pasos)")
        
        # Dibujar los niveles de la rama
        for j, paso in enumerate(ruta):
            conector = "  │     " if i < len(soluciones) else "        "
            indentacion = "  " * j
            # Solo mostrar los primeros pasos y el final para no saturar
            if j < 3 or j == len(ruta) - 1:
                marca = "└── " if j == len(ruta) - 1 else "├── "
                print(f"{conector}{indentacion}{marca}{paso}")
            elif j == 3:
                print(f"{conector}{indentacion}└── ... (pasos intermedios) ...")

    # --- CONCLUSIÓN ---
    soluciones.sort(key=len)
    mejor = soluciones[0]
    print(f"ANÁLISIS FINAL:")
    print(f"La MEJOR SOLUCIÓN es la RUTA que tiene {len(mejor)} movimientos.")
    print(f"Es la ganadora por eficiencia algorítmica (menor profundidad en el árbol).")

if __name__ == "__main__":
    busqueda_jarras()