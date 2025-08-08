import base64


class EncryptUtil:

    def __init__(self) -> None:
        pass

    def encode_base64(self, data: str) -> str:
        if isinstance(data, str):
            data = data.encode("utf-8")
        return base64.b64encode(data).decode("utf-8")

    def decode_base64(self, data: str) -> str:
        data = data.encode("utf-8")
        return base64.b64decode(data).decode("utf-8")
