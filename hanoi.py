from collections import deque


def bfs(initial_state, with_occurrence_test=False):
    """
    Breadth-First Search (recherche en largeur)
    Explore tous les états niveau par niveau
    """
    queue = deque([(initial_state, [initial_state])])
    visited = set() if with_occurrence_test else None
    nodes_explored = 0

    while queue:
        current_state, path = queue.popleft()
        nodes_explored += 1

        # Vérification si on a atteint l'objectif
        if hanoi_is_goal(current_state):
            return path, nodes_explored

        # Test d'occurrence : éviter de revisiter un état
        if with_occurrence_test:
            state_tuple = tuple(map(tuple, current_state)) if isinstance(current_state[0], list) else tuple(
                current_state)
            if state_tuple in visited:
                continue
            visited.add(state_tuple)

        # Explorer les états successeurs
        for next_state in hanoi_next_states(current_state):
            queue.append((next_state, path + [next_state]))

    return None, nodes_explored  # Pas de solution trouvée


def dfs(initial_state, with_occurrence_test=False, max_depth=10000):
    """
    Depth-First Search (recherche en profondeur)
    Explore en profondeur avant d'explorer en largeur
    """
    stack = [(initial_state, [initial_state], 0)]
    visited = set() if with_occurrence_test else None
    nodes_explored = 0

    while stack:
        current_state, path, depth = stack.pop()
        nodes_explored += 1

        # Limitation de profondeur pour éviter les boucles infinies
        if depth > max_depth:
            continue

        # Vérification si on a atteint l'objectif
        if hanoi_is_goal(current_state):
            return path, nodes_explored

        # Test d'occurrence
        if with_occurrence_test:
            state_tuple = tuple(map(tuple, current_state)) if isinstance(current_state[0], list) else tuple(
                current_state)
            if state_tuple in visited:
                continue
            visited.add(state_tuple)

        # Explorer les états successeurs
        for next_state in hanoi_next_states(current_state):
            stack.append((next_state, path + [next_state], depth + 1))

    return None, nodes_explored




# ============================================================================
# EXERCICE 1 : TOURS DE HANOÏ
# ============================================================================

"""
    on peut coder un etat de cette facon
    état = [tour_A, tour_B, tour_C]
    liste de 3 listes représentant les 3 tours
    ou chaque tour represente une liste des nombres des disques

    Chaque tour est une liste de nombres où :

    Le nombre = la taille du disque
    Le dernier élément de la liste = disque du haut de la tour
    Le premier élément = disque du bas de la tour
"""

def hanoi_is_goal(state, n_disks=4):
    """Vérifie si tous les disques sont sur la dernière tour"""
    return len(state[2]) == n_disks and state[2] == list(range(n_disks, 0, -1))


def hanoi_next_states(state):
    """
    Génère tous les états successeurs valides pour les tours de Hanoï

    État : liste de 3 listes représentant les 3 tours [tour_A, tour_B, tour_C]
    Chaque tour contient des disques (nombres), où un petit nombre = petit disque
    """
    print(f"\n📥 État actuel : {state}\n")

    successors = []

    # Pour chaque paire de tours (source, destination)
    for i in range(3): # Tour SOURCE (0, 1, 2)
        for j in range(3): # Tour DESTINATION (0, 1, 2)
            if i != j and len(state[i]) > 0:  # Si tour source non vide
                # Vérifier si le mouvement est valide
                top_disk = state[i][-1]  # Disque du haut de la tour source et on fait les verifications des regles

                # On peut placer le disque si tour destination vide OU si disque destination > disque source
                if len(state[j]) == 0 or state[j][-1] > top_disk:
                    # Créer le nouvel état
                    new_state = [tower[:] for tower in state]  # Copie profonde
                    new_state[i].pop()  # Retirer le disque de la source
                    new_state[j].append(top_disk)  # Ajouter le disque à la destination
                    successors.append(new_state)
                    print(f"  → Nouvel état : {new_state}")


    return successors

def solve_hanoi(n_disks=4):
    """Résout le problème des tours de Hanoï"""
    print(f"\n{'=' * 70}")
    print(f"RÉSOLUTION DES TOURS DE HANOÏ AVEC {n_disks} DISQUES")
    print(f"{'=' * 70}\n")

    # État initial : tous les disques sur la première tour
    initial_state = [ list(range(n_disks, 0, -1)), [], []]

    #Tous les disques sur la derniere tour
    print(f"État initial : {initial_state}")
    final_state = [[], [], list(range(n_disks, 0, -1))]
    print(f"État final souhaité : {final_state}")

    """
    Test avec les differents algo: recherche en largeur d'abord et profondeur d'abord
    """
    # # largeur d'abord sans occurence
    # path, nodes_explored = bfs(initial_state)
    # print("Solution 1")
    # print("path", path)
    # print("nodes_explored", nodes_explored)

    #profondeur d'abord sans occurence
    path, nodes_explored = dfs(initial_state)

    print("Solution 2")
    print("path", path)
    print("nodes_explored", nodes_explored)



if __name__ == '__main__':
    print("Test")
    solve_hanoi()
