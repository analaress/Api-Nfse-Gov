from fastapi import APIRouter, Response
from fastapi.responses import JSONResponse

from app.services.dps_service import consultar_dps, validar_dps_head

router = APIRouter(prefix="/dps")


@router.get("/{id_dps}")
def get_dps(id_dps: str):
    result = consultar_dps(id_dps)
    body = result.get("body")
    status_code = int(result.get("status_code", 502))
    if isinstance(body, dict):
        return JSONResponse(status_code=status_code, content=body)
    return JSONResponse(status_code=status_code, content={"raw": body})


@router.head("/{id_dps}")
def head_dps(id_dps: str):
    status_code = validar_dps_head(id_dps)
    return Response(status_code=status_code)
