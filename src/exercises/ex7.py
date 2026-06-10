"""
PAC 4 - Anna Saliente Andrés
Exercici 7
"""

import pandas as pd
import matplotlib.pyplot as plt
import networkx as nx
from config import NOM_ALUMNE, DATE_TIME


def graf(data: pd.DataFrame, selected_teams: list) -> None:
    """
    Crea un graf de connexions entre els equips seleccionats.

    Args:
        data (pd.DataFrame): DataFrame amb les columnes 'HomeTeam' i 'AwayTeam'
        selected_teams (list): Llista dels equips seleccionats (top 5)
    """
    # Filtrem les files on els dos equips estiguin a la llista
    mask = (data['HomeTeam'].isin(selected_teams)) & (data['AwayTeam'].isin(selected_teams))
    df_filtered = data[mask]

    # Comptem connexions entre equips
    connections = {}

    for _, row in df_filtered.iterrows():
        home = row['HomeTeam']
        away = row['AwayTeam']

        # Ordenem per tenir una clau única (independent de qui sigui local)
        key = tuple(sorted([home, away]))

        if key in connections:
            connections[key] += 1
        else:
            connections[key] = 1

    # Creem el graf
    g = nx.Graph()

    # Afegim arestes amb el pes (nombre de connexions)
    for (team1, team2), weight in connections.items():
        g.add_edge(team1, team2, weight=weight)

    # Establim les posicions dels nodes en cercle
    pos = nx.circular_layout(g)

    # Dibuixem el graf
    plt.figure(figsize=(12, 10))

    # Dibuixem nodes
    nx.draw_networkx_nodes(g, pos, node_color='lightblue',
                           node_size=3000, edgecolors='black')

    # Dibuixem arestes amb gruix segons el pes
    edges = g.edges()
    weights = [g[u][v]['weight'] for u, v in edges]
    nx.draw_networkx_edges(g, pos, width=[w / 10 for w in weights],
                           edge_color='gray', alpha=0.7)

    # Dibuixem etiquetes dels nodes
    nx.draw_networkx_labels(g, pos, font_size=10, font_weight='bold')

    # Afegim etiquetes amb el pes a les arestes
    edge_labels = {(u, v): g[u][v]['weight'] for u, v in edges}
    nx.draw_networkx_edge_labels(g, pos, edge_labels=edge_labels, font_size=9)

    plt.title("Graf de connexions entre els 5 millors equips", fontsize=16)
    plt.axis('off')
    plt.tight_layout()

    # Guardem la imatge
    filename = f"img/grafica_ex7_{NOM_ALUMNE}_{DATE_TIME}.png"
    plt.savefig(filename, dpi=150, bbox_inches="tight")
    print(f"Gràfica guardada: {filename}")

    plt.show()
