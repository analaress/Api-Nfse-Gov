from lxml import etree
from signxml import XMLSigner, methods

DSIG_NS = "http://www.w3.org/2000/09/xmldsig#"


def assinar_xml_por_elemento(
    xml_conteudo: str,
    elemento_id: str,
    key_pem: bytes,
    cert_pem: bytes,
    mover_assinatura_para_indice: int | None = None,
) -> str:
    parser = etree.XMLParser(remove_blank_text=True)
    root = etree.fromstring(xml_conteudo.encode("utf-8"), parser)

    elementos = root.xpath(f'//*[local-name()="{elemento_id}"]')
    if not elementos:
        raise ValueError(f"XML nao contem {elemento_id}.")

    elemento = elementos[0]
    id_ref = elemento.get("Id")
    if not id_ref:
        raise ValueError(f"{elemento_id} sem atributo Id.")
    elemento.set("Id", id_ref)

    signer = XMLSigner(
        method=methods.enveloped,
        signature_algorithm="rsa-sha256",
        digest_algorithm="sha256",
        c14n_algorithm="http://www.w3.org/2001/10/xml-exc-c14n#",
    )
    signer.namespaces = {None: signer.namespaces["ds"]}

    signed_root = signer.sign(
        root,
        key=key_pem,
        cert=cert_pem,
        reference_uri="#" + id_ref,
        always_add_key_value=False,
    )

    sig = signed_root.find(f"{{{DSIG_NS}}}Signature")
    if mover_assinatura_para_indice is not None and sig is not None and sig.getparent() is signed_root:
        signed_root.remove(sig)
        signed_root.insert(mover_assinatura_para_indice, sig)

    return etree.tostring(
        signed_root,
        encoding="UTF-8",
        xml_declaration=True,
        pretty_print=False,
    ).decode("utf-8")


def assinar_dps(xml_conteudo: str, key_pem: bytes, cert_pem: bytes) -> str:
    return assinar_xml_por_elemento(xml_conteudo, "infDPS", key_pem, cert_pem, mover_assinatura_para_indice=1)
