"""
PAC 4 - Anna Saliente Andrés
Exercici 2
"""

import pandas as pd
import matplotlib.pyplot as plt
from config import NOM_ALUMNE, DATE_TIME

def total_matches(data: pd.DataFrame) -> pd.DataFrame:

    """
    Retorna un dataframe amb el número de partits jugats per cada equip durant tots els anys.

    Args:
      data(pd.DataFrame): DataFrame amb les columnes H i A.

    Returns:
      pd.DataFrame: Dataframe amb el número de partits jugats per cada equip durant tots els anys.
    """

    # Comptem els partits com a local i com a visitant

    home_counts = data['HomeTeam'].value_counts().reset_index()
    away_counts = data['AwayTeam'].value_counts().reset_index()

    home_counts.columns = ['Equip', 'Partits local']
    away_counts.columns = ['Equip', 'Partits visitant']

    # Unim els dos df
    matches_total = pd.merge(home_counts, away_counts, on='Equip', how='outer').fillna(0)

    # Calculem el total
    matches_total['Total'] = matches_total['Partits local'] + matches_total['Partits visitant']

    # Ordenem per total
    matches_total = matches_total.sort_values(by='Total', ascending=False)

    # Seleccionem només la columna d'equips i partits totals
    matches_team_total = matches_total[['Equip', 'Total']]

    return matches_team_total



def plot_matches_team_total(matches_team_total: pd.DataFrame) -> None:

    """
    Representa la informació de partits jugats per cada equip durant tots els anys.

    Args:
      matches_team_total(pd.DataFrame): Dataframe amb el número de partits jugats 
      per cada equip durant tots els anys.

    """

    # Dades que volem representar
    equip = matches_team_total['Equip']
    partits_total = matches_team_total['Total']

    # Creem la figura i el plot
    plt.bar(equip, partits_total)
    plt.xlabel('Equip')
    plt.ylabel('Partits total')
    plt.title('Partits jugats per cada equip durant tots els anys')
    plt.tight_layout()
    plt.xticks(rotation=90, fontsize=8)

    # Guardem la figura
    filename = f"img/grafica_ex2_{NOM_ALUMNE}_{DATE_TIME}.png"
    plt.savefig(filename)

    # Mostrem la figura
    plt.show()
