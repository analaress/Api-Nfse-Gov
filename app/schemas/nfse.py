from pydantic import BaseModel, Field


class NFSEPostRequest(BaseModel):
    xml: str = Field(..., description="XML DPS bruto para assinatura e envio.")
