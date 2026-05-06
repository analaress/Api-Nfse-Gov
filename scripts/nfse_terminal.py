import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from app.clients.nfse_client import SefinError
from app.domain.cancelamento_padrao import CHAVE_ACESSO_PADRAO, montar_cancelamento_padrao
from app.domain.dps_padrao import montar_dps_padrao
from app.services.dps_service import consultar_dps
from app.services.cancelamento_service import cancelar_nfse_por_dados, preparar_cancelamento_para_envio
from app.services.nfse_service import consultar_nfse, preparar_dps_para_envio, processar_nfse_por_dados
from app.utils.gerar_infdps import gerar_id_dps


def _print_json(data: object) -> None:
    print(json.dumps(data, indent=2, ensure_ascii=False))


def _default_id_dps() -> str:
    req = montar_dps_padrao()
    return gerar_id_dps(req.c_loc_emi, req.prest.cnpj, req.serie, req.n_dps)


def build() -> None:
    req = montar_dps_padrao()
    xml, xml_assinado, xml_base64, _, _ = preparar_dps_para_envio(req)

    output_dir = ROOT / "output"
    output_dir.mkdir(exist_ok=True)
    (output_dir / "dps_montada.xml").write_text(xml, encoding="utf-8")
    (output_dir / "dps_assinada.xml").write_text(xml_assinado, encoding="utf-8")
    (output_dir / "dps_gzip_base64.txt").write_text(xml_base64, encoding="ascii")

    _print_json(
        {
            "id_dps": _default_id_dps(),
            "xml_montado": str(output_dir / "dps_montada.xml"),
            "xml_assinado": str(output_dir / "dps_assinada.xml"),
            "base64": str(output_dir / "dps_gzip_base64.txt"),
            "base64_tamanho": len(xml_base64),
        }
    )


def post() -> None:
    resposta = processar_nfse_por_dados(montar_dps_padrao())
    _print_json(resposta)


def get(chave_acesso: str) -> None:
    resposta = consultar_nfse(chave_acesso)
    _print_json(resposta)


def get_dps(id_dps: str | None) -> None:
    resposta = consultar_dps(id_dps or _default_id_dps())
    _print_json(resposta)


def cancel_build(chave_acesso: str | None) -> None:
    req = montar_cancelamento_padrao()
    if chave_acesso:
        req.chave_acesso = chave_acesso

    xml, xml_assinado, xml_base64, _, _ = preparar_cancelamento_para_envio(req)

    output_dir = ROOT / "output"
    output_dir.mkdir(exist_ok=True)
    (output_dir / "cancelamento_pedido.xml").write_text(xml, encoding="utf-8")
    (output_dir / "cancelamento_pedido_assinado.xml").write_text(xml_assinado, encoding="utf-8")
    (output_dir / "cancelamento_pedido_gzip_base64.txt").write_text(xml_base64, encoding="ascii")

    _print_json(
        {
            "chave_acesso": req.chave_acesso,
            "xml_montado": str(output_dir / "cancelamento_pedido.xml"),
            "xml_assinado": str(output_dir / "cancelamento_pedido_assinado.xml"),
            "base64": str(output_dir / "cancelamento_pedido_gzip_base64.txt"),
            "base64_tamanho": len(xml_base64),
        }
    )


def cancel_post(chave_acesso: str | None) -> None:
    req = montar_cancelamento_padrao()
    if chave_acesso:
        req.chave_acesso = chave_acesso

    resposta = cancelar_nfse_por_dados(req)
    _print_json(resposta)


def main() -> int:
    parser = argparse.ArgumentParser(description="Teste terminal da NFS-e Nacional.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("build", help="Monta a DPS, assina, compacta com gzip e gera base64.")
    subparsers.add_parser("post", help="Envia a DPS padrao montada em memoria via POST /nfse.")
    get_parser = subparsers.add_parser("get", help="Consulta uma NFS-e por chave de acesso via GET /nfse/{chave}.")
    get_parser.add_argument("chave_acesso")
    get_dps_parser = subparsers.add_parser("get-dps", help="Consulta uma DPS por ID via GET /dps/{id}.")
    get_dps_parser.add_argument("id_dps", nargs="?")
    cancel_build_parser = subparsers.add_parser(
        "cancel-build",
        help="Monta o pedido de cancelamento, assina, compacta com gzip e gera base64.",
    )
    cancel_build_parser.add_argument("chave_acesso", nargs="?", default=CHAVE_ACESSO_PADRAO)
    cancel_post_parser = subparsers.add_parser(
        "cancel-post",
        help="Envia o pedido de cancelamento via POST /nfse/{chave}/eventos.",
    )
    cancel_post_parser.add_argument("chave_acesso", nargs="?", default=CHAVE_ACESSO_PADRAO)

    args = parser.parse_args()

    try:
        if args.command == "build":
            build()
        elif args.command == "post":
            post()
        elif args.command == "get":
            get(args.chave_acesso)
        elif args.command == "get-dps":
            get_dps(args.id_dps)
        elif args.command == "cancel-build":
            cancel_build(args.chave_acesso)
        elif args.command == "cancel-post":
            cancel_post(args.chave_acesso)
    except SefinError as exc:
        _print_json({"erro": str(exc), "status_code": exc.status_code, "erros": exc.erros})
        return 1
    except Exception as exc:
        _print_json({"erro": str(exc)})
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
