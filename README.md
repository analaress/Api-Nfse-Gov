# API NFS-e Nacional

Projeto em FastAPI para montar, assinar, compactar e enviar DPS/NFS-e para o ambiente nacional, consultar NFS-e/DPS e registrar cancelamento.

O fluxo do projeto depende apenas dos dados informados no codigo/JSON, do certificado digital e das rotas da SEFIN.

## Requisitos

- Python 3.11+
- Certificado digital `.pfx`
- Senha do certificado
- Acesso ao ambiente da NFS-e Nacional

## Configuracao

Crie o arquivo `.env` a partir do exemplo:

```bash
cp .env.example .env
```

Edite o `.env`:

```env
SEFIN_BASE_URL=https://sefin.producaorestrita.nfse.gov.br/SefinNacional
NFSE_PFX_PATH=/caminho/do/certificado.pfx
NFSE_PFX_PASSWORD=sua_senha_do_certificado
```

## Instalar

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Rodar API

```bash
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Acesse:

- `http://127.0.0.1:8000`
- `http://127.0.0.1:8000/docs`

## Rotas

- `POST /api/nfse/enviar`: envia a DPS padrao.
- `POST /api/nfse/enviar-json`: envia DPS com JSON.
- `GET /api/nfse/{chave_acesso}`: consulta NFS-e.
- `GET /api/dps/{id_dps}`: consulta DPS.
- `HEAD /api/dps/{id_dps}`: valida DPS.
- `POST /api/cancelamento/enviar`: envia cancelamento padrao.
- `POST /api/cancelamento/enviar-json`: envia cancelamento com JSON.

## Scripts

Ver comandos:

```bash
venv/bin/python scripts/nfse_terminal.py --help
```

Montar DPS, assinar e gerar base64:

```bash
venv/bin/python scripts/nfse_terminal.py build
```

Enviar DPS padrao:

```bash
venv/bin/python scripts/nfse_terminal.py post
```

Consultar NFS-e:

```bash
venv/bin/python scripts/nfse_terminal.py get CHAVE_DE_ACESSO
```

Consultar DPS:

```bash
venv/bin/python scripts/nfse_terminal.py get-dps ID_DPS
```

Montar cancelamento:

```bash
venv/bin/python scripts/nfse_terminal.py cancel-build CHAVE_DE_ACESSO
```

Enviar cancelamento:

```bash
venv/bin/python scripts/nfse_terminal.py cancel-post CHAVE_DE_ACESSO
```

Os arquivos gerados pelos comandos `build` e `cancel-build` ficam em `output/`.
