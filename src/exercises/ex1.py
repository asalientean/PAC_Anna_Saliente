"""
PAC 4 - Anna Saliente Andrés
Exercici 1
"""

import pandas as pd
import matplotlib.pyplot as plt
from config import NOM_ALUMNE, DATE_TIME

def load_and_eda(file: str) -> pd.DataFrame:
  
    """
    Carrega el dataset i elimina les columnes "HTHG", "HTAG", "HTR".
    Mostra els primers i últims valors del dataset, i la informació més rellevant.

    Args:
      file (str): Ruta del fitxer

    Returns:
      pd.DataFrame: Dataframe amb el fitxer i les columnes eliminades.
    """
    # Carreguem el dataset
    data = pd.read_csv(file)

    # Eliminem columnes
    data = data.drop(columns=["HTHG", "HTAG", "HTR"])

    # Mostrem els primers i últims valors
    print("Primers 5 registres:")
    print(data.head())
    print("\nUltims 5 registres:")
    print(data.tail())

    # Mostrem la informació més rellevant
    print("\nInformació sobre el dataset:")
    print(data.info())

    return data


def plot_home_away_goals(data: pd.DataFrame) -> None:

    """
    Conté una figura amb dos plots. En la gràfica es mostra com és 
    la distribució de gols marcats pels equips de casa i pels equips de fora.

    Args:
      data(pd.DataFrame): DataFrame amb les columnes FTHG i FTAG.

    """
    # Dades que volem representar
    home_goals = data["FTHG"]
    away_goals = data["FTAG"]

    # Creem la figura i els dos plots
    _, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 5))

    # Representació dels dos boxplots
    ax1.boxplot(home_goals)
    ax1.set_title("Gols marcats per l'equip local")
    ax2.boxplot(away_goals)
    ax2.set_title("Gols marcats per l'equip visitant")

    # Guardem la figura
    filename = f"img/grafica_ex1_{NOM_ALUMNE}_{DATE_TIME}.png"
    plt.savefig(filename)

    # Mostrem la figura
    plt.show()



