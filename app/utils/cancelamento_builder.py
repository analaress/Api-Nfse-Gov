from lxml import etree

from app.schemas.cancelamento import CancelamentoRequestSchema

NS = "http://www.sped.fazenda.gov.br/nfse"
TIPO_EVENTO_CANCELAMENTO = "101101"


def _add(parent, tag: str, value: str):
    el = etree.SubElement(parent, f"{{{NS}}}{tag}")
    el.text = value
    return el


def gerar_id_pedido_cancelamento(chave_acesso: str) -> str:
    return f"PRE{chave_acesso}{TIPO_EVENTO_CANCELAMENTO}"


def gerar_xml_pedido_cancelamento(req: CancelamentoRequestSchema) -> str:
    ped = etree.Element(f"{{{NS}}}pedRegEvento", nsmap={None: NS})
    ped.set("versao", "1.01")

    inf = etree.SubElement(ped, f"{{{NS}}}infPedReg")
    inf.set("Id", gerar_id_pedido_cancelamento(req.chave_acesso))

    _add(inf, "tpAmb", str(req.tp_amb))
    _add(inf, "verAplic", req.ver_aplic)
    _add(inf, "dhEvento", req.dh_evento)
    _add(inf, "CNPJAutor", req.cnpj_autor)
    _add(inf, "chNFSe", req.chave_acesso)

    evento = etree.SubElement(inf, f"{{{NS}}}e{TIPO_EVENTO_CANCELAMENTO}")
    _add(evento, "xDesc", "Cancelamento de NFS-e")
    _add(evento, "cMotivo", str(req.c_motivo))
    _add(evento, "xMotivo", req.x_motivo)

    return etree.tostring(
        ped,
        encoding="UTF-8",
        xml_declaration=True,
        pretty_print=False,
    ).decode("utf-8")

