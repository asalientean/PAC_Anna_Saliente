"""
PAC 4 - Anna Saliente Andrés
Exercici 5
"""

import pandas as pd


def add_points(data: pd.DataFrame) -> pd.DataFrame:

    """
    Afegeix al dataset els punts aconseguits com a local i com a visitant, per cada partit. 
    És a dir, crea les   columnes points_home i points_away, que poden agafar el valor de 3, 1 o 0.

    Args:
      data(pd.DataFrame): DataFrame amb les columnes H, A i FTR.

    Returns:
      pd.DataFrame: Dataframe amb els punts aconseguits com a local i com a visitant.

    """

    # Creem una còpia per no modificar l'original
    df_copy = data.copy()

    # Situem la puntuació pels equips locals
    df_copy['points_home'] = df_copy['FTR'].apply(lambda x: 3 if x == 'H' else (1 if x == 'D' else 0))

    # Situem la puntuació per als visitants
    df_copy['points_away'] = df_copy['FTR'].apply(lambda x: 3 if x == 'A' else (1 if x == 'D' else 0))

    return df_copy


def fun_total_points(data: pd.DataFrame) -> tuple[pd.Series, pd.DataFrame]:

    """
    Calcula el total de punts aconseguits i acumulats des de 1995 per cada equip.

    Args:
      data(pd.DataFrame): DataFrame amb les columnes 'HomeTeam', 'AwayTeam', 'points_home'
      i 'points_away'.

    Returns:
      tuple: (Series, Dataframe) amb els punts totals per equip.
        - Series: índex = equip, valor = punts totals
        - Dataframe: índex = equip, valor = punts

    """

    # Calculem els punts com a local
    points_home = data.groupby('HomeTeam')['points_home'].sum()

    # Calculem els punts com a visitant
    points_away = data.groupby('AwayTeam')['points_away'].sum()

    # Combinem
    total_points = points_home.add(points_away, fill_value=0)

    # Ordenem
    total_points = total_points.sort_values(ascending=False)

    # Convertim a dataframe
    total_points_df = total_points.to_frame()

    return total_points, total_points_df


def all_time_winner(df_total_points: pd.DataFrame) -> tuple:

    """
    Retorna el guanyador d'aquesta lliga històrica i acumulada (l'equip que ha acumulat més punts).

    Args:
      df_total_points(pd.DataFrame): Dataframe amb les columnes 'Equips' i 'Punts'.

    Returns:
      tuple: (equip, punts) -> l'equip guanyador i els seus punts totals.

    """
    winner_team = df_total_points.index[0]
    winner_points = df_total_points.iloc[0, 0]

    return winner_team, winner_points
