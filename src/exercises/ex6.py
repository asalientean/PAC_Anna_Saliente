"""
PAC 4 - Anna Saliente Andrés
Exercici 6
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
from config import NOM_ALUMNE, DATE_TIME


def fun_total_goals(data: pd.DataFrame) -> tuple[int, int, int]:

    """
    Calcula el total  de gols marcats com a local, com a visitant i com a total.

    Args:
      data(pd.DataFrame): DataFrame amb les columnes 'FTHG' i 'FTAG'.

    Returns:
      tupla de tres números enters: (home_goals, away_goals, total_goals).

    """
    # Gols dels equips locals i visitants
    home_goals = data['FTHG'].sum()
    away_goals = data['FTAG'].sum()

    # I els gols totlas
    total_goals = home_goals + away_goals

    return home_goals, away_goals, total_goals


def fun_total_goals_by_team(data: pd.DataFrame) -> tuple:
    """
    Calcula el total de gols marcats com a local, com a visitant i com a total per a cada equip.

    Args:
      data(pd.DataFrame): DataFrame amb les columnnes 'HomeTeam', 'AwayTeam', 'FTHG' i 'FTAG'.

    Returns:
      tupla de tres dataframes: (home_goals_by_team, away_goals_by_team, total_goals_by_team).
    """

    # Calculem els gols com a local per cada equip
    home_goals_per_team = data.groupby('HomeTeam')['FTHG'].sum().reset_index()
    home_goals_per_team.columns = ['Equip', 'GolsLocal']

    # Calculem els gols com a visitant per cada equip
    away_goals_per_team = data.groupby('AwayTeam')['FTAG'].sum().reset_index()
    away_goals_per_team.columns = ['Equip', 'GolsVisitant']

    # Combinem els dos df
    total_goals_by_team = pd.merge(home_goals_per_team, away_goals_per_team, on='Equip', how='outer').fillna(0)

    # Calculem el total
    total_goals_by_team['TotalGols'] = total_goals_by_team['GolsLocal'] + total_goals_by_team['GolsVisitant']

    # Generem els dataframes
    home_result = home_goals_per_team[['Equip', 'GolsLocal']].rename(columns={'GolsLocal': 'Gols'})
    away_result = away_goals_per_team[['Equip', 'GolsVisitant']].rename(columns={'GolsVisitant': 'Gols'})
    total_result = total_goals_by_team[['Equip', 'TotalGols']].rename(columns={'TotalGols': 'Gols'})

    # Ordenem
    home_result = home_result.sort_values('Gols', ascending=False).reset_index(drop=True)
    away_result = away_result.sort_values('Gols', ascending=False).reset_index(drop=True)
    total_result = total_result.sort_values('Gols', ascending=False).reset_index(drop=True)

    return home_result, away_result, total_result


def fun_summary_1996_2025(df_punts: pd.DataFrame,
                          df_home_gols: pd.DataFrame,
                          df_away_gols: pd.DataFrame,
                          df_total_gols: pd.DataFrame) -> pd.DataFrame:
    """
    Crea el dataframe summary_1996_2025 a partir de la concatenació dels 4 dataframes.
    """
    df_punts = df_punts[['Equip', 'PuntsTotals']].rename(columns={'PuntsTotals': 'Valor'})
    df_punts['Metrica'] = 'Punts'

    df_home = df_home_gols[['Equip', 'Gols']].rename(columns={'Gols': 'Valor'})
    df_home['Metrica'] = 'GolsCasa'

    df_away = df_away_gols[['Equip', 'Gols']].rename(columns={'Gols': 'Valor'})
    df_away['Metrica'] = 'GolsFora'

    df_total = df_total_gols[['Equip', 'Gols']].rename(columns={'Gols': 'Valor'})
    df_total['Metrica'] = 'GolsTotals'

    summary = pd.concat([df_punts, df_home, df_away, df_total], ignore_index=True)
    summary = summary[['Equip', 'Metrica', 'Valor']]
    
    return summary


def podium(summary_df: pd.DataFrame) -> None:
    """
    Crea una gràfica de pòdium amb els 3 millors equips en punts.

    Args:
        summary_df (pd.DataFrame): DataFrame amb columnes 'Equip', 'Metrica', 'Valor'
    """

    os.makedirs("img", exist_ok=True)

    # Filtrem només les files de punts
    punts_df = summary_df[summary_df['Metrica'] == 'Punts'].copy()

    # Ordenem per punts, i seleccionem els 3 primers
    top3 = punts_df.sort_values('Valor', ascending=False).head(3).reset_index(drop=True)

    equips = top3['Equip'].tolist()
    valors = top3['Valor'].tolist()

    # Establim quines son les posicions del pòdium
    x_positions = [0, 1, 2]
    colors = ['silver', 'gold', '#cd7f32']  
    labels = [equips[1], equips[0], equips[2]]
    values = [valors[1], valors[0], valors[2]]

    # Generem gràfica
    plt.figure(figsize=(8, 6))
    bars = plt.bar(x_positions, values, color=colors, edgecolor='black', width=0.6)

    # Afegim els noms dels equips
    for b, label in zip(bars, labels):
        plt.text(b.get_x() + b.get_width()/2, b.get_height() + 10,
                 label, ha='center', va='bottom', fontsize=12, fontweight='bold')

    # Traiem etiquetes dels eixos
    plt.xticks([])
    plt.yticks([])
    plt.xlabel('')
    plt.ylabel('')

    # Posem un títol
    plt.title("PÒDIUM HISTÒRIC DE LA LLIGA (1995-2025)", fontsize=16, fontweight='bold')


    # Guardem la imatge
    filename = f"img/grafica_ex6_podium_{NOM_ALUMNE}_{DATE_TIME}.png"
    plt.savefig(filename, dpi=150, bbox_inches="tight")
    print(f"Gràfica guardada: {filename}")

    plt.show()


