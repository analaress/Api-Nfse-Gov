from app.schemas.cancelamento import CancelamentoRequestSchema


CHAVE_ACESSO_PADRAO = "chaveDeAcessoDaNfse"


def montar_cancelamento_padrao() -> CancelamentoRequestSchema:
    return CancelamentoRequestSchema(
        tp_amb=2,
        ver_aplic="EmissorWeb_1.4.0.27",
        dh_evento="2026-02-19T10:00:00-03:00",
        cnpj_autor="cnpjDaEmpresa",
        chave_acesso=CHAVE_ACESSO_PADRAO,
        c_motivo=1,
        x_motivo="Erro na emissao da NFS-e",
    )
