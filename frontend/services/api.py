import requests
from frontend.config import API_URL, REQUEST_TIMEOUT


def request(method: str, path: str, **kwargs):
    """
    Devuelve (data, error). Si hay error, data es None y error es un texto
    listo para mostrar en pantalla. Nunca lanza excepciones a la interfaz.
    """
    try:
        resp = requests.request(method, f"{API_URL}{path}", timeout=REQUEST_TIMEOUT, **kwargs)
    except requests.exceptions.RequestException:
        return None, "No se pudo conectar con el servidor. ¿Está levantado main.py?"

    if resp.ok:
        return resp.json(), None

    try:
        detail = resp.json().get("detail")
    except ValueError:
        detail = None
    if not isinstance(detail, str):
        detail = "Datos inválidos" if resp.status_code == 422 else f"Error {resp.status_code}"
    return None, detail
