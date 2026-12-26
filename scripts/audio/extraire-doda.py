"""Sort de DODa-audio les enregistrements cités dans doda.json, nommés par identifiant de contenu.

Usage : python3 -I scripts/audio/extraire-doda.py <dossier de sortie>
Demande `pyarrow` et les fichiers .parquet du jeu de données dans sources/doda-audio/ (hors de Git).
"""
import glob
import json
import os
import sys

import pyarrow.parquet as pq

racine = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sortie = sys.argv[1]
with open(os.path.join(racine, "scripts", "audio", "doda.json"), encoding="utf-8") as f:
    voulus = {}
    for identifiant, rang in json.load(f).items():
        voulus.setdefault(rang, []).append(identifiant)

os.makedirs(sortie, exist_ok=True)
rang = 0
ecrits = 0
for fichier in sorted(glob.glob(os.path.join(racine, "sources", "doda-audio", "*.parquet"))):
    for lot in pq.ParquetFile(fichier).iter_batches(columns=["audio"], batch_size=500):
        colonne = lot.column(0)
        for i in range(lot.num_rows):
            for identifiant in voulus.get(rang, []):
                with open(os.path.join(sortie, f"{identifiant}.wav"), "wb") as f:
                    f.write(colonne[i].as_py()["bytes"])
                ecrits += 1
            rang += 1
print(f"{ecrits} enregistrements extraits sur {sum(map(len, voulus.values()))} demandés")
sys.exit(0 if ecrits == sum(map(len, voulus.values())) else 1)
