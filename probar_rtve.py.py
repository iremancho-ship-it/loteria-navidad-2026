import requests
from bs4 import BeautifulSoup

url = "https://www.rtve.es/loterias/loteria-navidad/Loteria_80000.shtml"
try:
    response = requests.get(url, timeout=25, headers={"User-Agent": "Mozilla/5.0"})
    print("HTTP:", response.status_code)
    response.raise_for_status()
    text = BeautifulSoup(response.text, "html.parser").get_text(" ", strip=True)
    if "80438" in text.replace(".", "") and "Premio" in text:
        print("OK: RTVE accesible y contiene el numero de control 80438.")
    else:
        raise RuntimeError("RTVE responde, pero no se ha podido validar el contenido del listado.")
except Exception as exc:
    print("ERROR: no se ha validado el acceso desde GitHub:", exc)
    raise
