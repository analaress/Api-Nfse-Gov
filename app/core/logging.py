import logging
import uuid
from contextvars import ContextVar

request_id_ctx: ContextVar[str] = ContextVar("request_id", default="")

logger = logging.getLogger("nfse")

def setup_logging():
    old_factory = logging.getLogRecordFactory()

    def record_factory(*args, **kwargs):
        record = old_factory(*args, **kwargs)
        record.request_id = request_id_ctx.get() or "-"
        return record

    logging.setLogRecordFactory(record_factory)
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s request_id=%(request_id)s %(name)s: %(message)s",
    )

def bind_request_id() -> str:
    rid = uuid.uuid4().hex
    request_id_ctx.set(rid)
    return rid

def get_request_id() -> str:
    return request_id_ctx.get() or ""
