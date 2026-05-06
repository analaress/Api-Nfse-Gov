import tempfile
from contextlib import contextmanager


@contextmanager
def mtls_cert_paths(cert_pem: bytes, key_pem: bytes):
    with tempfile.NamedTemporaryFile(suffix=".pem", delete=True) as cert_file, tempfile.NamedTemporaryFile(
        suffix=".pem", delete=True
    ) as key_file:
        cert_file.write(cert_pem)
        cert_file.flush()
        key_file.write(key_pem)
        key_file.flush()
        yield (cert_file.name, key_file.name)
