import qrcode
from PIL import Image, ImageDraw

url = "https://github.com/andr-migue"

qr = qrcode.QRCode(
    version = None,           
    error_correction = qrcode.constants.ERROR_CORRECT_H,
    box_size = 50,            
    border = 2,               
)

qr.add_data(url)
qr.make(True)

img = qr.make_image(fill_color = "black", back_color = "white").convert("RGBA")

logo = Image.open("img/avatar.jpg")

qr_width, qr_height = img.size
logo_max_size = int(qr_width * 0.3)

logo.thumbnail((logo_max_size, logo_max_size), Image.LANCZOS)

logo_width, logo_height = logo.size
pos_x = (qr_width - logo_width) // 2
pos_y = (qr_height - logo_height) // 2

img.paste(logo, (pos_x, pos_y), logo if logo.mode == 'RGBA' else None)

img.save("andr-migue.png")