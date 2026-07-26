from pathlib import Path

import qrcode
from PIL import Image

_ERROR_CORRECTION_MAP = {
    "L": qrcode.constants.ERROR_CORRECT_L,
    "M": qrcode.constants.ERROR_CORRECT_M,
    "Q": qrcode.constants.ERROR_CORRECT_Q,
    "H": qrcode.constants.ERROR_CORRECT_H,
}


def generate_qr(
    data: str,
    *,
    logo_path: Path | None = None,
    logo_scale: float = 0.3,
    fill_color: str = "black",
    back_color: str = "white",
    box_size: int = 10,
    border: int = 2,
    error_correction: str = "H",
    version: int | None = None,
) -> Image.Image:
    """Generate a QR code image, optionally embedding a centered logo.

    When embedding a logo, prefer error_correction="H" so the code remains
    scannable despite the occluded modules.
    """
    if not 0.0 < logo_scale < 1.0:
        raise ValueError("logo_scale must be between 0 and 1 (exclusive)")

    ec = _ERROR_CORRECTION_MAP[error_correction.upper()]

    qr = qrcode.QRCode(
        version=version,
        error_correction=ec,
        box_size=box_size,
        border=border,
    )
    qr.add_data(data)
    qr.make(fit=version is None)

    img = qr.make_image(fill_color=fill_color, back_color=back_color).convert("RGBA")

    if logo_path is None:
        return img

    logo = Image.open(logo_path)
    qr_width, qr_height = img.size
    logo_max = int(qr_width * logo_scale)
    logo.thumbnail((logo_max, logo_max), Image.LANCZOS)

    logo_width, logo_height = logo.size
    pos_x = (qr_width - logo_width) // 2
    pos_y = (qr_height - logo_height) // 2

    img.paste(logo, (pos_x, pos_y), logo if logo.mode == "RGBA" else None)
    return img
