"""
main.py - Punt d'entrada del projecte
Executa els exercicis de forma incremental amb l'argument -ex
"""

import argparse

from exercises.ex1 import load_and_eda, plot_home_away_goals
from exercises.ex2 import total_matches, plot_matches_team_total
from exercises.ex3 import goals_distribution, plot_goals_distribution
from exercises.ex4 import FTR, plot_FTR
from exercises.ex5 import add_points, fun_total_points, all_time_winner
from exercises.ex6 import (fun_total_goals, fun_total_goals_by_team, 
                           fun_summary_1996_2025, podium)
from exercises.ex7 import graf
from config import NOM_ALUMNE, DATE_TIME


def main():
    """Executa els exercicis de forma incremental"""
    parser = argparse.ArgumentParser(description="Executa els exercicis de la PAC4")
    parser.add_argument('-ex', type=int, help="Executar fins a l'exercici X (1-7)")
    args = parser.parse_args()
    
    max_ex = args.ex if args.ex else 7
    
    print("=" * 70)
    print(f"PAC4 - Anàlisi de la Lliga (1995-2025)")
    print(f"Alumna: {NOM_ALUMNE}")
    print(f"Data execució: {DATE_TIME}")
    print("=" * 70)
    
    # Carregar dataset
    df = load_and_eda("src/data/LaLiga_Matches.csv")
    
    # Exercici 1
    if max_ex >= 1:
        print("\n" + "=" * 50)
        print("EXERCICI 1 - Distribució de gols (boxplot)")
        print("=" * 50)
        plot_home_away_goals(df)
    
    # Exercici 2
    if max_ex >= 2:
        print("\n" + "=" * 50)
        print("EXERCICI 2 - Partits totals per equip")
        print("=" * 50)
        df_matches = total_matches(df)
        print("TOP 10 EQUIPS AMB MÉS PARTITS:")
        print(df_matches.head(10))
        max_matches = df_matches['Total'].max()
        always_first = df_matches[df_matches['Total'] == max_matches]['Equip'].tolist()
        print(f"Equips que sempre han estat a 1a divisió: {always_first}")
        plot_matches_team_total(df_matches)
    
    # Exercici 3
    if max_ex >= 3:
        print("\n" + "=" * 50)
        print("EXERCICI 3 - Distribució de gols")
        print("=" * 50)
        dist_home, dist_away = goals_distribution(df)
        print("DISTRIBUCIÓ GOLS A CASA:")
        print(dist_home.head(10))
        plot_goals_distribution(dist_home, dist_away)
    
    # Exercici 4
    if max_ex >= 4:
        print("\n" + "=" * 50)
        print("EXERCICI 4 - Resultats H/A/D")
        print("=" * 50)
        df_ftr = FTR(df)
        print(df_ftr)
        total = df_ftr['Partits'].sum()
        pct_home = (df_ftr[df_ftr['Resultat'] == 'H']['Partits'].values[0] / total) * 100
        print(f"Percentatge de victòries locals: {pct_home:.2f}%")
        plot_FTR(df_ftr)
    
    # Exercici 5
    if max_ex >= 5:
        print("\n" + "=" * 50)
        print("EXERCICI 5 - Punts i classificació global")
        print("=" * 50)
        df_points = add_points(df)
        _, df_total_points = fun_total_points(df_points)
        print("TOP 10 PUNTS PER EQUIP:")
        print(df_total_points.head(10))
        winner_team, winner_points = all_time_winner(df_total_points)
        print(f"GUANYADOR HISTÒRIC: {winner_team} ({winner_points} punts)")
    
    # Exercici 6
    if max_ex >= 6:
        print("\n" + "=" * 50)
        print("EXERCICI 6 - Gols totals, summary i pòdium")
        print("=" * 50)
        home_goals, away_goals, total_goals = fun_total_goals(df)
        print(f"Gols locals: {home_goals}")
        print(f"Gols visitants: {away_goals}")
        print(f"Gols totals: {total_goals}")
        
        home_gols, away_gols, total_gols_team = fun_total_goals_by_team(df)
        print("TOP 10 GOLS TOTALS PER EQUIP:")
        print(total_gols_team.head(10))
        
        df_points = add_points(df)
        _, df_total_points = fun_total_points(df_points)
        df_total_points = df_total_points.reset_index()
        df_total_points.columns = ['Equip', 'PuntsTotals']
        
        df_summary = fun_summary_1996_2025(df_total_points, home_gols, away_gols, total_gols_team)
        print("SUMMARY (primeres 20 files):")
        print(df_summary.head(20))
        
        podium(df_summary)
    
    # Exercici 7
    if max_ex >= 7:
        print("\n" + "=" * 50)
        print("EXERCICI 7 - Graf de connexions")
        print("=" * 50)
        df_points = add_points(df)
        _, df_total_points = fun_total_points(df_points)
        df_total_points = df_total_points.reset_index()
        df_total_points.columns = ['Equip', 'PuntsTotals']
        top5 = df_total_points.head(5)['Equip'].tolist()
        print(f"Top 5 equips: {top5}")
        graf(df, top5)
    
    print("\n" + "=" * 70)
    print("Execució completada")
    print("=" * 70)


if __name__ == "__main__":
    main()