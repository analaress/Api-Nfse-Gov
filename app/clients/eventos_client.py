import requests

from app.clients.nfse_client import SefinError
from app.core.config import SEFIN_BASE_URL
from app.core.logging import logger
from app.utils.mtls import mtls_cert_paths

NFSE_PATH = "/nfse"


class EventosClient:
    def __init__(self, base_url: str = SEFIN_BASE_URL):
        self.base_url = base_url.rstrip("/")

    def registrar_evento_nfse(self, chave_acesso: str, xml_base64: str, key_pem: bytes, cert_pem: bytes) -> dict:
        url = f"{self.base_url}{NFSE_PATH}/{chave_acesso}/eventos"
        payload = {"pedidoRegistroEventoXmlGZipB64": xml_base64}

        with mtls_cert_paths(cert_pem, key_pem) as cert_tuple:
            try:
                response = requests.post(
                    url,
                    json=payload,
                    cert=cert_tuple,
                    headers={"Content-Type": "application/json; charset=utf-8"},
                    timeout=60,
                )
            except requests.RequestException as exc:
                logger.exception("Falha de transporte/TLS ao registrar evento de NFS-e.")
                raise SefinError("Falha ao comunicar com a SEFIN.") from exc

        try:
            data = response.json()
        except ValueError:
            data = response.text

        logger.info("SEFIN POST /nfse/{chave}/eventos status=%s chave=%s", response.status_code, chave_acesso)
        logger.info("SEFIN POST /nfse/{chave}/eventos response=%s", data)

        erros = []
        if isinstance(data, dict):
            erros = data.get("erros") or data.get("erro") or []
        if erros:
            logger.warning("SEFIN eventos erros=%s", erros)

        if response.status_code >= 400:
            raise SefinError("SEFIN retornou erro HTTP.", status_code=response.status_code, erros=erros)

        if erros:
            raise SefinError("SEFIN retornou erros de negocio.", status_code=response.status_code, erros=erros)

        if not isinstance(data, dict):
            raise SefinError("Resposta invalida da SEFIN.", status_code=response.status_code)

        return data

