from pydantic import BaseModel


class CancelamentoRequestSchema(BaseModel):
    tp_amb: int = 2
    ver_aplic: str = "EmissorWeb_1.4.0.27"
    dh_evento: str
    cnpj_autor: str
    chave_acesso: str
    c_motivo: int = 1
    x_motivo: str

