import requests
from urllib.parse import quote_plus

# Usaremos TheSportsDB pública (key=1) para búsquedas de ejemplo.
BASE = "https://www.thesportsdb.com/api/v1/json/1"

def search_players(query):
    """Buscar jugadores por nombre. Devuelve la lista de jugadores o [] si no hay resultados."""
    if not query:
        return []
    q = quote_plus(query)
    url = f"{BASE}/searchplayers.php?p={q}"
    try:
        r = requests.get(url, timeout=8)
        r.raise_for_status()
        data = r.json()
        return data.get('player') or []
    except Exception:
        return []

def get_player_by_id(api_id):
    """Obtener detalle de jugador por id de TheSportsDB"""
    if not api_id:
        return None
    url = f"{BASE}/lookupplayer.php?id={api_id}"
    try:
        r = requests.get(url, timeout=8)
        r.raise_for_status()
        data = r.json()
        players = data.get('players')
        if players:
            return players[0]
    except Exception:
        return None
