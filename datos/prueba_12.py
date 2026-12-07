from estructuras.grafo_ponderado import GrafoPonderado


def cargar_red_12():
    """
    Reconstruye la red principal de 12 estaciones (D1-D12) y 20 aristas de la Fase 1,
    ampliada con pesos reales (km), coordenadas (x, y) y nivel de congestion (%).
    """
    grafo = GrafoPonderado(dirigido=False)

    # 1. Registro de las 12 estaciones con coordenadas territoriales (km)
    estaciones = {
        "D1":  (1, 9),  # Estación periférica noroccidental
        "D2":  (5, 7),  # Portal central norte
        "D3":  (1, 6),  # Corredor occidental
        "D4":  (5, 4),  # Portal central sur
        "D5":  (5, 9),  # Nodo de transferencia nororiental
        "D6":  (8, 8),  # Nodo de transferencia oriental superior
        "D7":  (9, 9),  # Estación de cierre circuito noreste
        "D8":  (9, 6),  # Nodo de enlace oriental inferior
        "D9":  (2, 3),  # Portal suroccidental
        "D10": (5, 2),  # Estación interna anillo sur
        "D11": (7, 2),  # Terminal sur de convergencia
        "D12": (10, 3),  # Estación periférica suroriental
    }

    for nombre, (x, y) in estaciones.items():
        grafo.agregar_estacion(nombre, x, y)

    # 2. Registro de las 20 conexiones bidireccionales exactas de Fase 1
    # Formato: (origen, destino, peso_km, congestion_porcentaje)
    # El orden mantiene la adyacencia exacta de D5 ['D2', 'D1', 'D6', 'D7']
    conexiones = [
        ("D2", "D5", 3, 65),
        ("D1", "D3", 4, 30),
        ("D1", "D5", 5, 40),
        ("D2", "D4", 4, 85),
        ("D2", "D6", 3, 70),
        ("D2", "D8", 5, 60),
        ("D3", "D9", 4, 35),
        ("D4", "D9", 3, 75),
        ("D4", "D10", 3, 50),
        ("D4", "D11", 3, 80),
        ("D5", "D6", 4, 55),
        ("D5", "D7", 5, 25),
        ("D6", "D7", 2, 30),
        ("D6", "D8", 3, 60),
        ("D7", "D8", 4, 35),
        ("D8", "D12", 4, 45),
        ("D9", "D10", 3, 40),
        ("D9", "D11", 5, 65),
        ("D10", "D11", 3, 45),
        ("D11", "D12", 4, 50),
    ]

    for origen, destino, peso, congestion in conexiones:
        grafo.agregar_conexion(origen, destino, peso, congestion)

    return grafo