"""
PAC 4 - Anna Saliente Andrés
Exercici 4
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
from config import NOM_ALUMNE, DATE_TIME


def FTR(data: pd.DataFrame) -> pd.DataFrame:

    """
    Retorna el número de partits que han guanyat els locals, que han guanyat els visitants, 
    o que han empatat (draw), en forma de dataframe (dataframe ftr).

    Args:
      data(pd.DataFrame): DataFrame amb les columnes H, A i FTR.

    Returns:
      pd.DataFrame: Dataframe amb el número de partits que han guanyat els locals, que han guanyat els visitants, 
      o que han empatat (draw).
    """

    # Calculem el número de partits que han guanyat els locals, que han guanyat els visitants, 
    # o que han empatat (draw)
    ftr = data['FTR'].value_counts().reset_index()
    ftr.columns = ['Resultat', 'Partits']

    return ftr


def plot_FTR(ftr: pd.DataFrame) -> None:

    """
    Representa la informació dels partits guanyats a casa, fora i empats.

    Args:
          ftr (pd.DataFrame): DataFrame amb les columnes 'Resultat' i 'Partits'.

    """

    os.makedirs("img", exist_ok=True)

    # Dades que volem representar
    resultat = ftr['Resultat']
    partits = ftr['Partits']

    # Creem la figura i el plot
    plt.bar(resultat, partits)
    plt.xlabel('Resultat')
    plt.ylabel('Partits')
    plt.title('Partits guanyats a casa/fora')
    plt.tight_layout()
    plt.xticks(fontsize=8)

    # Guardem la figura
    filename = f"img/grafica_ex4_{NOM_ALUMNE}_{DATE_TIME}.png"
    plt.savefig(filename)

    # Mostrem la figura
    plt.show()


