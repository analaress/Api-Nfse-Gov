from fastapi import APIRouter

from app.schemas.cancelamento import CancelamentoRequestSchema
from app.services.cancelamento_service import cancelar_nfse_padrao, cancelar_nfse_por_dados

router = APIRouter(prefix="/cancelamento")


@router.post("/enviar")
def enviar_cancelamento_padrao():
    return cancelar_nfse_padrao()


@router.post("/enviar-json")
def enviar_cancelamento_json(req: CancelamentoRequestSchema):
    return cancelar_nfse_por_dados(req)

