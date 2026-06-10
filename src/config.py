"""Configuració global del projecte"""

import os
from datetime import datetime

# Variables globals
NOM_ALUMNE = "Anna Saliente Andrés"
DATE_TIME = datetime.now().strftime('%Y%m%d_%H%M%S')

# Crear carpeta img si no existeix
os.makedirs("img", exist_ok=True)
