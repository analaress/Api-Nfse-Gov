from app.utils.certificado import extrair_certificado_e_chave
from app.core.config import PFX_PASSWORD, PFX_PATH


def carregar_credenciais_mock() -> tuple[bytes, bytes]:
    if not PFX_PATH or not PFX_PASSWORD:
        raise RuntimeError("Configure NFSE_PFX_PATH e NFSE_PFX_PASSWORD no ambiente ou no arquivo .env.")

    key, cert = extrair_certificado_e_chave(PFX_PATH, PFX_PASSWORD.encode("utf-8"))
    return key, cert
