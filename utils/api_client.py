import logging

import requests

from config import settings

logger = logging.getLogger(__name__)


class ApiClient:
    """Cliente HTTP reutilizable: arma las peticiones y registra cada una en el log."""

    def __init__(self, base_url=settings.API_BASE_URL):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({
            "Accept": "application/json",
            "User-Agent": "qa-automation-tfi/1.0",
        })

    def _request(self, method, endpoint, **kwargs):
        url = f"{self.base_url}{endpoint}"
        logger.info(
            "%s %s | params=%s | body=%s",
            method, url, kwargs.get("params"), kwargs.get("json"),
        )
        response = self.session.request(
            method, url, timeout=settings.API_TIMEOUT, **kwargs
        )
        logger.info(
            "Respuesta: %s en %.0f ms",
            response.status_code, response.elapsed.total_seconds() * 1000,
        )
        return response

    def get(self, endpoint, params=None):
        return self._request("GET", endpoint, params=params)

    def post(self, endpoint, payload):
        return self._request("POST", endpoint, json=payload)

    def delete(self, endpoint):
        return self._request("DELETE", endpoint)

    def close(self):
        self.session.close()