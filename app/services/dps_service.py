from app.clients.dps_client import DPSClient
from app.services.credenciais_service import carregar_credenciais_mock

client = DPSClient()


def consultar_dps(id_dps: str) -> dict:
    key, cert = carregar_credenciais_mock()
    return client.consultar_dps(id_dps, key, cert)


def validar_dps_head(id_dps: str) -> int:
    key, cert = carregar_credenciais_mock()
    return client.validar_dps_head(id_dps, key, cert)
