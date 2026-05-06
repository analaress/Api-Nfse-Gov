from app.clients.eventos_client import EventosClient
from app.domain.cancelamento_padrao import montar_cancelamento_padrao
from app.schemas.cancelamento import CancelamentoRequestSchema
from app.services.credenciais_service import carregar_credenciais_mock
from app.utils.assinatura import assinar_xml_por_elemento
from app.utils.cancelamento_builder import gerar_xml_pedido_cancelamento
from app.utils.xml_utils import compactar_base64

client = EventosClient()


def preparar_cancelamento_para_envio(req: CancelamentoRequestSchema) -> tuple[str, str, str, bytes, bytes]:
    xml = gerar_xml_pedido_cancelamento(req)
    key, cert = carregar_credenciais_mock()

    xml_assinado = assinar_xml_por_elemento(xml, "infPedReg", key, cert)
    xml_final = compactar_base64(xml_assinado)

    return xml, xml_assinado, xml_final, key, cert


def cancelar_nfse_por_dados(req: CancelamentoRequestSchema) -> dict:
    _, _, xml_final, key, cert = preparar_cancelamento_para_envio(req)
    return client.registrar_evento_nfse(req.chave_acesso, xml_final, key, cert)


def cancelar_nfse_padrao() -> dict:
    return cancelar_nfse_por_dados(montar_cancelamento_padrao())
