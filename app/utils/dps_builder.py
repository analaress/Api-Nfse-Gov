from lxml import etree

from app.schemas.dps import DPSRequestSchema
from app.utils.gerar_infdps import gerar_id_dps

NS = "http://www.sped.fazenda.gov.br/nfse"


def _add(parent, tag: str, value: str):
    el = etree.SubElement(parent, f"{{{NS}}}{tag}")
    el.text = value
    return el


def gerar_xml_dps(req: DPSRequestSchema) -> str:
    dps = etree.Element(f"{{{NS}}}DPS", nsmap={None: NS})
    dps.set("versao", "1.01")

    id_dps = gerar_id_dps(req.c_loc_emi, req.prest.cnpj, req.serie, req.n_dps)
    inf = etree.SubElement(dps, f"{{{NS}}}infDPS")
    inf.set("Id", id_dps)

    _add(inf, "tpAmb", str(req.tp_amb))
    _add(inf, "dhEmi", req.dh_emi)
    _add(inf, "verAplic", req.ver_aplic)
    _add(inf, "serie", str(req.serie))
    _add(inf, "nDPS", str(req.n_dps))
    _add(inf, "dCompet", req.d_compet)
    _add(inf, "tpEmit", str(req.tp_emit))
    _add(inf, "cLocEmi", str(req.c_loc_emi))

    prest = etree.SubElement(inf, f"{{{NS}}}prest")
    _add(prest, "CNPJ", req.prest.cnpj)
    _add(prest, "fone", req.prest.fone)
    _add(prest, "email", req.prest.email)
    reg = etree.SubElement(prest, f"{{{NS}}}regTrib")
    _add(reg, "opSimpNac", str(req.prest.reg_trib.op_simp_nac))
    _add(reg, "regEspTrib", str(req.prest.reg_trib.reg_esp_trib))

    toma = etree.SubElement(inf, f"{{{NS}}}toma")
    _add(toma, "CNPJ", req.toma.cnpj)
    _add(toma, "xNome", req.toma.x_nome)
    end = etree.SubElement(toma, f"{{{NS}}}end")
    end_nac = etree.SubElement(end, f"{{{NS}}}endNac")
    _add(end_nac, "cMun", req.toma.end.end_nac.c_mun)
    _add(end_nac, "CEP", req.toma.end.end_nac.cep)
    _add(end, "xLgr", req.toma.end.x_lgr)
    _add(end, "nro", req.toma.end.nro)
    _add(end, "xBairro", req.toma.end.x_bairro)
    _add(toma, "fone", req.toma.fone)
    _add(toma, "email", req.toma.email)

    serv = etree.SubElement(inf, f"{{{NS}}}serv")
    loc = etree.SubElement(serv, f"{{{NS}}}locPrest")
    _add(loc, "cLocPrestacao", req.serv.c_loc_prestacao)
    cserv = etree.SubElement(serv, f"{{{NS}}}cServ")
    _add(cserv, "cTribNac", req.serv.c_trib_nac)
    _add(cserv, "xDescServ", req.serv.x_desc_serv)

    valores = etree.SubElement(inf, f"{{{NS}}}valores")
    vprest = etree.SubElement(valores, f"{{{NS}}}vServPrest")
    _add(vprest, "vServ", f"{req.v_serv:.2f}")

    trib = etree.SubElement(valores, f"{{{NS}}}trib")
    trib_mun = etree.SubElement(trib, f"{{{NS}}}tribMun")
    _add(trib_mun, "tribISSQN", str(req.trib.trib_issqn))
    _add(trib_mun, "tpRetISSQN", str(req.trib.tp_ret_issqn))
    tot_trib = etree.SubElement(trib, f"{{{NS}}}totTrib")
    p_tot_trib = etree.SubElement(tot_trib, f"{{{NS}}}pTotTrib")
    _add(p_tot_trib, "pTotTribFed", f"{req.trib.p_tot_trib_fed:.2f}")
    _add(p_tot_trib, "pTotTribEst", f"{req.trib.p_tot_trib_est:.2f}")
    _add(p_tot_trib, "pTotTribMun", f"{req.trib.p_tot_trib_mun:.2f}")

    return etree.tostring(
        dps,
        encoding="UTF-8",
        xml_declaration=True,
        pretty_print=False,
    ).decode("utf-8")
