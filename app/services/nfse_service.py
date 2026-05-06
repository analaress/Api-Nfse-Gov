from app.clients.nfse_client import NFSEClient
from app.domain.dps_padrao import montar_dps_padrao
from app.schemas.dps import DPSRequestSchema
from app.services.credenciais_service import carregar_credenciais_mock
from app.utils.assinatura import assinar_dps
from app.utils.dps_builder import gerar_xml_dps
from app.utils.xml_utils import compactar_base64

client = NFSEClient()


def preparar_dps_para_envio(req: DPSRequestSchema) -> tuple[str, str, str, bytes, bytes]:
    xml = gerar_xml_dps(req)
    key, cert = carregar_credenciais_mock()

    xml_assinado = assinar_dps(xml, key, cert)
    xml_final = compactar_base64(xml_assinado)

    return xml, xml_assinado, xml_final, key, cert


def processar_nfse_por_dados(req: DPSRequestSchema):
    _, _, xml_final, key, cert = preparar_dps_para_envio(req)
    return client.envia_nfse(xml_final, key, cert)


def processar_nfse_padrao():
    return processar_nfse_por_dados(montar_dps_padrao())


def consultar_nfse(chave_acesso: str) -> dict:
    key, cert = carregar_credenciais_mock()
    return client.consultar_nfse(chave_acesso, key, cert)
