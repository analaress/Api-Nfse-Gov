import requests

from app.core.config import SEFIN_BASE_URL
from app.core.logging import logger
from app.utils.mtls import mtls_cert_paths

NFSE_PATH = "/nfse"

class SefinError(Exception):
    def __init__(self, message: str, status_code: int | None = None, erros: list | None = None):
        super().__init__(message)
        self.status_code = status_code
        self.erros = erros or []


class NFSEClient:
    def __init__(self, base_url: str = SEFIN_BASE_URL):
        self.base_url = base_url.rstrip("/")
        self.nfse_url = f"{self.base_url}{NFSE_PATH}"

    def envia_nfse(self, xml_base64: str, key_pem: bytes, cert_pem: bytes) -> dict:
        payload = {"dpsXmlGZipB64": xml_base64}

        with mtls_cert_paths(cert_pem, key_pem) as cert_tuple:
            try:
                response = requests.post(
                    self.nfse_url,
                    json=payload,
                    cert=cert_tuple,
                    timeout=60,
                )
            except requests.RequestException as exc:
                logger.exception("Falha de transporte/TLS ao chamar SEFIN.")
                raise SefinError("Falha ao comunicar com a SEFIN.") from exc

        try:
            data = response.json()
        except ValueError:
            data = response.text

        logger.info("SEFIN status=%s", response.status_code)
        logger.info("SEFIN response=%s", data)

        erros = []
        if isinstance(data, dict):
            erros = data.get("erros") or data.get("erro") or []
        if erros:
            logger.warning("SEFIN erros=%s", erros)

        if response.status_code >= 400:
            raise SefinError("SEFIN retornou erro HTTP.", status_code=response.status_code, erros=erros)

        if erros:
            raise SefinError("SEFIN retornou erros de negocio.", status_code=response.status_code, erros=erros)

        if not isinstance(data, dict):
            raise SefinError("Resposta invalida da SEFIN.", status_code=response.status_code)

        return data

    def consultar_nfse(self, chave_acesso: str, key_pem: bytes, cert_pem: bytes) -> dict:
        url = f"{self.nfse_url}/{chave_acesso}"

        with mtls_cert_paths(cert_pem, key_pem) as cert_tuple:
            try:
                response = requests.get(
                    url,
                    cert=cert_tuple,
                    timeout=60,
                )
            except requests.RequestException as exc:
                logger.exception("Falha de transporte/TLS ao consultar NFS-e (GET).")
                raise SefinError("Falha ao comunicar com a SEFIN.") from exc

        try:
            body = response.json()
        except ValueError:
            body = response.text

        logger.info("SEFIN GET /nfse status=%s chave=%s", response.status_code, chave_acesso)
        logger.info("SEFIN GET /nfse response=%s", body)

        return {"status_code": response.status_code, "body": body}
