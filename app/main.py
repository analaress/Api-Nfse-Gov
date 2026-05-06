from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.clients.nfse_client import SefinError
from app.core.logging import bind_request_id, get_request_id, logger, setup_logging
from app.routers import cancelamento, dps, nfse

app = FastAPI(title="API NFSE", version="1.0.0")

app.include_router(nfse.router, prefix="/api", tags=["nfse"])
app.include_router(dps.router, prefix="/api", tags=["dps"])
app.include_router(cancelamento.router, prefix="/api", tags=["cancelamento"])

setup_logging()

@app.exception_handler(SefinError)
async def sefin_error_handler(request: Request, exc: SefinError):
    logger.warning("Falha SEFIN status=%s msg=%s erros=%s", exc.status_code, str(exc), exc.erros)
    return JSONResponse(
        status_code=502,
        content={"mensagem": "Falha ao processar requisicao no integrador nacional.", "request_id": get_request_id()},
    )


@app.exception_handler(Exception)
async def unhandled_error_handler(request: Request, exc: Exception):
    logger.exception("Erro nao tratado.")
    return JSONResponse(
        status_code=500,
        content={"mensagem": "Erro interno.", "request_id": get_request_id()},
    )

@app.middleware("http")
async def add_request_id(request: Request, call_next):
    rid = bind_request_id()
    response = await call_next(request)
    response.headers["X-Request-ID"] = rid
    return response

@app.get("/")
def health_check():
    return {"status": "ok"}
