import os
from pathlib import Path


def _load_dotenv() -> None:
    env_path = Path(__file__).resolve().parents[2] / ".env"
    if not env_path.exists():
        return

    for line in env_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


_load_dotenv()

SEFIN_BASE_URL = os.getenv(
    "SEFIN_BASE_URL",
    "https://sefin.producaorestrita.nfse.gov.br/SefinNacional",
)
PFX_PATH = os.getenv("NFSE_PFX_PATH", "")
PFX_PASSWORD = os.getenv("NFSE_PFX_PASSWORD", "")
