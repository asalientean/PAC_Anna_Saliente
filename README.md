# PAC4 - Anàlisi de la Lliga espanyola de futbol (1995-2025)

**Alumna:** Anna Saliente Andrés  
**Assignatura:** Programació per a la ciència de dades  
**Data:** Juny 2025

---

## Descripció del projecte

Aquest projecte analitza les dades històriques de la Lliga espanyola de futbol des de la temporada 1995-1996 fins a la 2024-2025. El dataset conté informació sobre partits, gols, resultats i equips.

Les funcionalitats implementades inclouen:

- Anàlisi exploratori de dades
- Distribució de gols (locals vs visitants)
- Partits totals per equip
- Classificació històrica per punts
- Gols totals per equip
- Pòdium històric
- Graf de connexions entre els millors equips

---

## Estructura del projecte

```
PAC4_Anna_Saliente/
│
├── src/
│ ├── main.py # Punt d'entrada
│ ├── config.py # Variables globals
│ │
│ ├── exercises/
│ │ ├── __init__.py
│ │ ├── ex1.py
│ │ ├── ex2.py
│ │ ├── ex3.py
│ │ ├── ex4.py
│ │ ├── ex5.py
│ │ ├── ex6.py
│ │ └── ex7.py
│ │
│ ├── data/
│ │ └── LaLiga_Matches.csv
│ │
│ └── img/ # Gràfiques generades
│
├── tests/
│ ├── __init__.py
│ └── test_ex6.py
│
├── doc/ # Documentació
├── screenshots/ # Captures de pantalla
│
├── requirements.txt
├── README.md
└── LICENSE
```

---

## Instal·lació

### 1. Crear i activar un entorn virtual

```bash
# Crear l'entorn
python -m venv venv

# Activar (Windows)
venv\Scripts\activate

# Activar (Linux/Mac)
source venv/bin/activate
```

### 2. Instal·lar dependències

```bash
pip install -r requirements.txt
```

## Execució del projecte

```bash
cd src
python main.py          # Executa tots els exercicis
python main.py -ex 5    # Executa exercicis 1 a 5
python main.py -h       # Veure ajuda
```

## Comprovació de l'estil
```bash
pylint src/
```

## Generació de la documentació
```bash
python -m pydoc -w src/exercises/
```

## Execució dels tests
```bash
python -m unittest discover tests
```

## Pujar el projecte a GitHub
```bash
git init
git add .
git commit -m "Primera versió - PAC4"
git remote add origin https://github.com/AnnaSaliente/PAC4_Anna_Saliente.git
git push -u origin main
```

## Llicència
Aquest projecte està sota la llicència MIT. Vegeu el fitxer LICENSE.

## Referències
Dataset: La Liga Results
Pandas: https://pandas.pydata.org/
Matplotlib: https://matplotlib.org/
NetworkX: https://networkx.org/