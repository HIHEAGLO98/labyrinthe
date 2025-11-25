from collections import deque

def bfs(initial_state):
    """
    Breadth-First Search (recherche en largeur)

    Args:
        initial_state: état de départ (un nombre)

    Returns:
        tuple: (chemin trouvé, nombre de nœuds explorés)
    """
    queue = deque([(initial_state, [initial_state])])
    visited = set()
    nodes_explored = 0

    while queue:
        current_state, path = queue.popleft()
        nodes_explored += 1

        # Éviter de revisiter un état
        if current_state in visited:
            continue
        visited.add(current_state)

        # Vérifier si on a atteint l'objectif
        if is_goal(current_state):
            return path, nodes_explored

        # Explorer les états successeurs
        for next_state in next_states(current_state):
            if next_state not in visited:
                queue.append((next_state, path + [next_state]))

    return None, nodes_explored


def is_goal(state):
    """
    Vérifie si on a atteint la sortie

    Args:
        state: position actuelle

    Returns:
        True si on est à la sortie (position 23), False sinon
    """
    return state == 23


def dfs(initial_state, max_depth=100):
    """
    Depth-First Search (recherche en profondeur)

    Args:
        initial_state: état de départ (un nombre)
        max_depth: profondeur maximale de recherche

    Returns:
        tuple: (chemin trouvé, nombre de nœuds explorés)
    """
    stack = [(initial_state, [initial_state], 0)]
    visited = set()
    nodes_explored = 0

    while stack:
        current_state, path, depth = stack.pop()
        nodes_explored += 1

        # Limiter la profondeur
        if depth > max_depth:
            continue

        # Éviter de revisiter un état
        if current_state in visited:
            continue
        visited.add(current_state)

        # Vérifier si on a atteint l'objectif
        if is_goal(current_state):
            return path, nodes_explored

        # Explorer les états successeurs
        for next_state in next_states(current_state):
            if next_state not in visited:
                stack.append((next_state, path + [next_state], depth + 1))

    return None, nodes_explored


graph = {
    1:[2, 3], #1 - ENTRÉE
    2:[1, 3, 7], #2
    3:[2, 4], #3
    4:[3, 5], #4
    5:[4, 6],  # 5
    6:[5], #6
    7:[2, 8], #7
    8:[7, 9], # 8
    9:[8, 10], # 9
    10:[9, 11, 12], #10
    11:[10, 12, 15], # 11
    12:[10, 11, 13], #12
    13:[12, 14], # 13
    14:[13, 19], #14
    15:[11, 16], #15
    16:[15, 17], #16
    17:[16, 18], #17
    18:[17], #18
    19:[14, 24, 20], #19
    20:[21, 24, 19], # 20
    21:[20, 22], #21
    22:[21, 23], #22
    23:[22], # 23 - SORTIE
    24:[19, 20], #24
    25:[24] # 25
}

def next_states(state):
    """
    Retourne la liste des états successeurs (positions accessibles)

    Args:
        state: position actuelle (un nombre entier)

    Returns:
        Liste des positions accessibles depuis state
    """
    if state in graph:
        successors = graph[state]
        print(f"  Positions accessibles : {successors}")
        return successors
    else:
        print(f"  ✗ Position {state} n'existe pas dans le graphe")
        return []  # Si le nœud n'existe pas, pas de successeurs


def print_solution(algorithm_name, path, nodes_explored):
    """Affiche la solution de manière lisible"""
    print("\n" + "=" * 70)
    print(f"RÉSULTAT : {algorithm_name}")
    print("=" * 70)

    if path:
        print(f"✅ Solution trouvée !")
        print(f"\n📊 Statistiques :")
        print(f"   - Position de départ : {path[0]}")
        print(f"   - Position d'arrivée : {path[-1]}")
        print(f"   - Longueur du chemin : {len(path) - 1} déplacements")
        print(f"   - Nœuds explorés : {nodes_explored}")

        print(f"\n🗺️  Chemin complet :")
        # Afficher le chemin par lignes de 10 positions
        for i in range(0, len(path), 10):
            chunk = path[i:i + 10]
            print(f"   {' → '.join(map(str, chunk))}")

        # Vérification
        print(f"\n✓ Vérification : is_goal({path[-1]}) = {is_goal(path[-1])}")
    else:
        print(f"❌ Aucune solution trouvée")
        print(f"   Nœuds explorés : {nodes_explored}")


def visualize_graph():
    """Affiche des informations sur le graphe"""
    print("\n" + "=" * 70)
    print("INFORMATIONS SUR LE LABYRINTHE")
    print("=" * 70)

    print(f"\n📊 Statistiques :")
    print(f"   - Nombre de positions : {len(graph)}")
    print(f"   - Position d'entrée : 1")
    print(f"   - Position de sortie : 23")

    # Trouver les culs-de-sac
    dead_ends = [node for node, neighbors in graph.items() if len(neighbors) <= 1]
    print(f"   - Culs-de-sac : {dead_ends}")

    # Positions bien connectées
    well_connected = [node for node, neighbors in graph.items() if len(neighbors) >= 3]
    print(f"   - Carrefours (≥3 sorties) : {well_connected}")


if __name__ == "__main__":
    print("=" * 70)
    print("TP5 - EXERCICE 2 : RÉSOLUTION DU LABYRINTHE")
    print("=" * 70)

    # Afficher les infos du graphe
    visualize_graph()

    #etat initial
    initial_states = 1

    print("\n\n" + "=" * 70)
    print(f"\n🎯 Position de départ : {initial_states}")
    print(f"🎯 Position d'arrivée : 23")

    # Test avec BFS
    print("\n\n" + "=" * 70)
    print("TEST 1 : ALGORITHME BFS")
    print("=" * 70)
    path_bfs, nodes_bfs = bfs(initial_states)
    print_solution("BFS (Breadth-First Search)", path_bfs, nodes_bfs)

    # Test avec DFS
    print("\n\n" + "=" * 70)
    print("TEST 2 : ALGORITHME DFS")
    print("=" * 70)
    path_dfs, nodes_dfs = dfs(initial_states)
    print_solution("DFS (Depth-First Search)", path_dfs, nodes_dfs)

    if path_bfs and path_dfs:
        print("\n📊 Longueur des chemins :")
        print(f"   BFS : {len(path_bfs) - 1} déplacements")
        print(f"   DFS : {len(path_dfs) - 1} déplacements")

        if len(path_bfs) < len(path_dfs):
            print(f"   → BFS a trouvé un chemin plus court ✓")
        elif len(path_bfs) > len(path_dfs):
            print(f"   → DFS a trouvé un chemin plus court (rare !)")
        else:
            print(f"   → Les deux chemins ont la même longueur")

        print(f"\n📊 Efficacité (nœuds explorés) :")
        print(f"   BFS : {nodes_bfs} nœuds")
        print(f"   DFS : {nodes_dfs} nœuds")

        if nodes_bfs < nodes_dfs:
            print(f"   → BFS est plus efficace en exploration")
        elif nodes_bfs > nodes_dfs:
            print(f"   → DFS est plus efficace en exploration")
        else:
            print(f"   → Même efficacité")
