import base64, gzip, io

def compactar_base64(xml: str) -> str:
    if isinstance(xml, str):
        xml = xml.encode("utf-8")

    buf = io.BytesIO()
    with gzip.GzipFile(filename="dps.xml", mode="wb", fileobj=buf, mtime=0) as gz:
        gz.write(xml)

    return base64.b64encode(buf.getvalue()).decode("ascii")
