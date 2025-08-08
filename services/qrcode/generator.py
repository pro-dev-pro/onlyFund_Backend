import base64
import io
import qrcode


class QrGenerator:
    def __init__(self):
        pass

    def getQrCodeString(self, data: str):

        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_H,
            box_size=10,
            border=4,
        )
        qr.add_data(data)
        qr.make(fit=True)
        img = qr.make_image(fill_color="black", back_color="white")
        buffer = io.BytesIO()
        img.save(buffer)
        qr_code = "data:image/png;base64," + base64.b64encode(buffer.getvalue()).decode(
            "utf-8"
        )
        return qr_code

    def getQrCodeFile(self, data: str):

        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_H,
            box_size=10,
            border=4,
        )
        qr.add_data(data)
        qr.make(fit=True)
        img = qr.make_image(fill_color="black", back_color="white")
        buffer = io.BytesIO()
        img.save(buffer)
        return buffer.getvalue()
