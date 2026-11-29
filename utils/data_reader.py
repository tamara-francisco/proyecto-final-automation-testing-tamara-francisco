import csv
import json
from pathlib import Path

# Carpeta data/, ubicada en la raíz del proyecto
DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def read_json(filename):
    with open(DATA_DIR / filename, encoding="utf-8") as f:
        return json.load(f)


def read_csv(filename):
    with open(DATA_DIR / filename, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))