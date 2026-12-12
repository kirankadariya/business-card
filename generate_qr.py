import os
from pathlib import Path

import qrcode


MAX_FIELD_LENGTH = 255
OUTPUT_DIR = Path("site")


def main():
    fields = {
        "name": os.environ.get("CARD_NAME", "").strip(),
        "email": os.environ.get("CARD_EMAIL", "").strip(),
        "phone number": os.environ.get("CARD_PHONE", "").strip(),
    }
    for label, value in fields.items():
        if not value:
            raise SystemExit(f"A contact {label} is required.")
        if len(value) > MAX_FIELD_LENGTH:
            raise SystemExit(f"Contact {label} must be at most {MAX_FIELD_LENGTH} characters.")

    name = fields["name"]
    email = fields["email"]
    phone = fields["phone number"]
    contact_text = "\n".join(
        [
            f"Name: {name}",
            f"Email: {email}",
            f"Phone number: {phone}",
        ]
    )

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    code = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=10,
        border=4,
    )
    code.add_data(contact_text)
    code.make(fit=True)
    code.make_image(fill_color="black", back_color="white").save(OUTPUT_DIR / "qr.png")

    (OUTPUT_DIR / "index.html").write_text(
        f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Business card QR code</title>
  <style>
    body {{ display: grid; min-height: 100vh; place-items: center; margin: 0; background: #f4f6f8; }}
    img {{ display: block; width: min(100vw, 22rem); height: auto; }}
  </style>
</head>
<body>
  <img src="qr.png" alt="QR code containing name, email, and phone number">
</body>
</html>
""",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
