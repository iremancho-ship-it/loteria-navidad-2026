#!/usr/bin/env python3
"""Lee las 20 páginas de RTVE y registra solo premios explícitos.
No certifica el sorteo ni calcula premios derivados.
"""
import json
import re
from datetime import datetime, timezone
from pathlib import Path
import requests
from bs4 import BeautifulSoup

BASE = "https://www.rtve.es/loterias/loteria-navidad/Loteria_{:05d}.shtml"
OUT = Path(__file__).with_name("resultados.json")
# RTVE muestra premios por serie; no convertir la ausencia de un número en cero.
PATTERN = re.compile(r"(?<!\d)(\d{1,2}(?:\.\d{3})?|\d{5})\s+(?:(?:P|Pedrea|[1-5][ºª]?\s*Premio)\s+)?([\d.]+)\s*€", re.I)

def main():
    session = requests.Session()
    session.headers.update({"User-Agent": "Mozilla/5.0"})
    prizes = {}
    pages = 0
    for start in range(0, 100000, 5000):
        url = BASE.format(start)
        response = session.get(url, timeout=30)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")
        for element in soup(["script", "style", "nav", "footer"]):
            element.decompose()
        text = soup.get_text(" ", strip=True)
        if "números premiados" not in text.lower():
            raise RuntimeError(f"No se reconoce el listado de RTVE: {url}")
        pages += 1
        for number, amount in PATTERN.findall(text):
            number = number.replace(".", "").zfill(5)
            value = int(amount.replace(".", ""))
            if not (start <= int(number) < start + 5000):
                continue
            if value not in (1000, 60000, 200000, 500000, 1250000, 4000000):
                continue
            prizes[number] = max(prizes.get(number, 0), value / 10)
    if pages != 20 or not prizes:
        raise RuntimeError("No se han podido validar las 20 páginas y premios explícitos.")
    data = {
        "status": "provisional", "complete": False,
        "updatedAt": datetime.now(timezone.utc).isoformat(),
        "prizes": prizes,
        "note": "Solo extracciones explícitas de RTVE. No incluye validación de premios derivados ni lista definitiva."
    }
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"Consultadas {pages} páginas; {len(prizes)} premios explícitos. Datos PROVISIONALES.")

if __name__ == "__main__":
    main()
