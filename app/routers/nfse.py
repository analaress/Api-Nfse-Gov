from fastapi import APIRouter
from fastapi.responses import JSONResponse

from app.schemas.dps import DPSRequestSchema
from app.services.nfse_service import consultar_nfse, processar_nfse_padrao, processar_nfse_por_dados

router = APIRouter(prefix="/nfse")

@router.post("/enviar")
def enviar_nfse():
    return processar_nfse_padrao()


@router.post("/enviar-json")
def enviar_nfse_json(req: DPSRequestSchema):
    return processar_nfse_por_dados(req)


@router.get("/{chave_acesso}")
def get_nfse(chave_acesso: str):
    result = consultar_nfse(chave_acesso)
    body = result.get("body")
    status_code = int(result.get("status_code", 502))
    if isinstance(body, dict):
        return JSONResponse(status_code=status_code, content=body)
    return JSONResponse(status_code=status_code, content={"raw": body})
