"""
PAC 4 - Anna Saliente Andrés
Exercici 3
"""

import pandas as pd
import matplotlib.pyplot as plt
from config import NOM_ALUMNE, DATE_TIME


def goals_distribution(data: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:

    """
    Retorna dos dataframes: distr_goals_home, distr_goals_away.
    Aquests dataframes contenen com a índex el número de gols marcats (per ex, FTHG), i com a 
    columna el número de partits en què es van marcar aquest número de gols.
    Per exemple, hi ha 2598 partits en que FTHG=0 (els equips locals no van marcar cap gol).

    Args:
      data(pd.DataFrame): DataFrame amb les columnes FTHG i FTAG.

    Returns:
      tuple[pd.DataFrame, pd.DataFrame]: Retorna dos dataframes: distr_goals_home, distr_goals_away.

    """

    # Calculem la distribució de gols dels equips locals
    distr_goals_home = data['FTHG'].value_counts().sort_index().reset_index()
    distr_goals_home.columns = ['Gols', 'Partits']
    distr_goals_home = distr_goals_home.set_index('Gols')

    # Calculem la distribució de gols dels equips visitants
    distr_goals_away = data['FTAG'].value_counts().sort_index().reset_index()
    distr_goals_away.columns = ['Gols', 'Partits']
    distr_goals_away = distr_goals_away.set_index('Gols')

    return distr_goals_home, distr_goals_away


def plot_goals_distribution(distr_goals_home: pd.DataFrame, distr_goals_away: pd.DataFrame) -> None:

    """
    Representa la informació de la distribució de gols dels equips locals i visitants.

    Args:
          distr_goals_home (pd.DataFrame): DataFrame amb índex de gols i 
          columna 'Partits' per locals.
          distr_goals_away (pd.DataFrame): DataFrame amb índex de gols i 
          columna 'Partits' per visitants.

    """

    # Dades que volem representar
    gols_home = distr_goals_home.index
    partits_home = distr_goals_home['Partits']
    gols_away = distr_goals_away.index
    partits_away = distr_goals_away['Partits']

    # Creem la figura i els dos plots
    _, (ax1, ax2) = plt.subplots(1, 2, figsize=(10,5))
    ax1.bar(gols_home, partits_home)
    ax1.set_title("Distribució de gols dels equips locals")
    ax1.set_xlabel("Gols")
    ax1.set_ylabel("Partits")

    ax2.bar(gols_away, partits_away)
    ax2.set_title("Distribució de gols dels equips visitants")
    ax2.set_xlabel("Gols")
    ax2.set_ylabel("Partits")
    plt.tight_layout()

    # Guardem la figura
    filename = f"img/grafica_ex3_{NOM_ALUMNE}_{DATE_TIME}.png"
    plt.savefig(filename)

    # Mostrem la figura
    plt.show()
