#!/usr/bin/env python3
"""Extrae únicamente premios explícitos de las tablas provisionales de SELAE.
No calcula premios derivados ni certifica resultados definitivos.
"""
import json
import re
from datetime import datetime, timezone
from pathlib import Path
import requests
from bs4 import BeautifulSoup

URL = "https://www.loteriasyapuestas.es/es/loteria-nacional/tablas-y-alambres.provisional"
OUT = Path(__file__).with_name("resultados.json")
# La web presenta cantidades por serie (10 décimos). Ejemplo: 1.000 € -> 100 € por décimo.
LINE = re.compile(r"^\s*(\d{5})\s+([\d.]+)(?:,\d{2})?\s*€\s*$")


def main():
    response = requests.get(URL, headers={"User-Agent": "Mozilla/5.0 (compatible; LoteriaPersonal/1.0)"}, timeout=35)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    # Solo tablas visibles dentro de la sección de extracciones; si la estructura cambia, fallar cerrado.
    heading = soup.find(string=re.compile(r"Tablas de extracciones", re.I))
    if not heading:
        raise RuntimeError("No se encuentra la sección de extracciones. No se actualizan los datos.")
    matches = {}
    # Buscar filas y celdas que contengan exactamente número e importe; no inferir resultados faltantes.
    for cell in soup.select("td, li"):
        text = " ".join(cell.stripped_strings)
        m = LINE.fullmatch(text)
        if not m:
            continue
        number, amount = m.groups()
        euros_serie = int(amount.replace(".", ""))
        if not 1000 <= euros_serie <= 4_000_000:
            continue
        value = euros_serie / 10
        matches[number] = max(matches.get(number, 0), value)
    if not matches:
        raise RuntimeError("No se pudieron extraer premios verificables; se conserva el JSON anterior.")
    data = {"status": "provisional", "complete": False,
            "updatedAt": datetime.now(timezone.utc).isoformat(),
            "prizes": matches,
            "note": "Solo premios explícitos extraídos de tablas provisionales, no comprobación completa."}
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"Extraídos {len(matches)} números explícitos. Estado provisional; NO comprobación completa.")

if __name__ == "__main__":
    main()
