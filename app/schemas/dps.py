from pydantic import BaseModel


class RegTribSchema(BaseModel):
    op_simp_nac: int
    reg_esp_trib: int = 0


class PrestadorSchema(BaseModel):
    cnpj: str
    fone: str
    email: str
    reg_trib: RegTribSchema


class EndNacSchema(BaseModel):
    c_mun: str
    cep: str


class EnderecoSchema(BaseModel):
    end_nac: EndNacSchema
    x_lgr: str
    nro: str
    x_bairro: str


class TomadorSchema(BaseModel):
    cnpj: str
    x_nome: str
    end: EnderecoSchema
    fone: str
    email: str


class ServicoSchema(BaseModel):
    c_loc_prestacao: str
    c_trib_nac: str
    x_desc_serv: str


class TribSchema(BaseModel):
    trib_issqn: int
    tp_ret_issqn: int
    p_tot_trib_fed: float
    p_tot_trib_est: float
    p_tot_trib_mun: float


class DPSRequestSchema(BaseModel):
    tp_amb: int = 2
    dh_emi: str
    ver_aplic: str = "EmissorWeb_1.4.0.27"
    serie: int
    n_dps: int
    d_compet: str
    tp_emit: int = 1
    c_loc_emi: str
    prest: PrestadorSchema
    toma: TomadorSchema
    serv: ServicoSchema
    v_serv: float
    trib: TribSchema
