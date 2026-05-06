import requests

from app.clients.nfse_client import SefinError
from app.core.config import SEFIN_BASE_URL
from app.core.logging import logger
from app.utils.mtls import mtls_cert_paths

DPS_PATH = "/dps"


class DPSClient:
    def __init__(self, base_url: str = SEFIN_BASE_URL):
        self.base_url = base_url.rstrip("/")

    def _build_url(self, id_dps: str) -> str:
        return f"{self.base_url}{DPS_PATH}/{id_dps}"

    def consultar_dps(self, id_dps: str, key_pem: bytes, cert_pem: bytes) -> dict:
        url = self._build_url(id_dps)

        with mtls_cert_paths(cert_pem, key_pem) as cert_tuple:
            try:
                response = requests.get(
                    url,
                    cert=cert_tuple,
                    timeout=60,
                )
            except requests.RequestException as exc:
                logger.exception("Falha de transporte/TLS ao consultar DPS (GET).")
                raise SefinError("Falha ao comunicar com a SEFIN.") from exc

        try:
            body = response.json()
        except ValueError:
            body = response.text

        logger.info("SEFIN GET /dps status=%s id_dps=%s", response.status_code, id_dps)
        logger.info("SEFIN GET /dps response=%s", body)

        return {"status_code": response.status_code, "body": body}

    def validar_dps_head(self, id_dps: str, key_pem: bytes, cert_pem: bytes) -> int:
        url = self._build_url(id_dps)

        with mtls_cert_paths(cert_pem, key_pem) as cert_tuple:
            try:
                response = requests.head(
                    url,
                    cert=cert_tuple,
                    timeout=60,
                )
            except requests.RequestException as exc:
                logger.exception("Falha de transporte/TLS ao consultar DPS (HEAD).")
                raise SefinError("Falha ao comunicar com a SEFIN.") from exc

        logger.info("SEFIN HEAD /dps status=%s id_dps=%s", response.status_code, id_dps)
        return response.status_code
