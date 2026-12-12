import html
import os
from pathlib import Path

import qrcode


MAX_FIELD_LENGTH = 255
OUTPUT_DIR = Path("site")


def escape_vcard(value):
    return (
        value.strip()
        .replace("\\", "\\\\")
        .replace("\r\n", "\n")
        .replace("\r", "\n")
        .replace("\n", "\\n")
        .replace(";", "\\;")
        .replace(",", "\\,")
    )


def main():
    fields = {
        "name": os.environ.get("CARD_NAME", "").strip(),
        "email": os.environ.get("CARD_EMAIL", "").strip(),
        "phone number": os.environ.get("CARD_PHONE", "").strip(),
        "title": os.environ.get("CARD_TITLE", "").strip(),
    }
    for label, value in fields.items():
        if not value:
            raise SystemExit(f"A contact {label} is required.")
        if len(value) > MAX_FIELD_LENGTH:
            raise SystemExit(f"Contact {label} must be at most {MAX_FIELD_LENGTH} characters.")

    name = fields["name"]
    email = fields["email"]
    phone = fields["phone number"]
    title = fields["title"]
    vcard = "\r\n".join(
        [
            "BEGIN:VCARD",
            "VERSION:3.0",
            f"FN:{escape_vcard(name)}",
            f"N:;{escape_vcard(name)};;;",
            f"TITLE:{escape_vcard(title)}",
            f"EMAIL;TYPE=INTERNET:{escape_vcard(email)}",
            f"TEL;TYPE=VOICE:{escape_vcard(phone)}",
            "END:VCARD",
        ]
    )

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    code = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=10,
        border=4,
    )
    code.add_data(vcard)
    code.make(fit=True)
    code.make_image(fill_color="black", back_color="white").save(OUTPUT_DIR / "qr.png")

    safe_name = html.escape(name)
    safe_email = html.escape(email)
    safe_phone = html.escape(phone)
    safe_title = html.escape(title)
    (OUTPUT_DIR / "index.html").write_text(
        f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{safe_name} | Business card</title>
  <style>
    body {{ font: 16px/1.5 system-ui, sans-serif; margin: 0; padding: 2rem 1rem; background: #f4f6f8; color: #17202a; }}
    main {{ max-width: 34rem; margin: 2rem auto; padding: 2rem; text-align: center; background: white; border-radius: 1rem; box-shadow: 0 0.5rem 2rem #17202a18; }}
    img {{ display: block; width: min(100%, 22rem); height: auto; margin: 1rem auto; }}
    a {{ display: inline-block; padding: 0.7rem 1rem; color: white; background: #0969da; border-radius: 0.5rem; text-decoration: none; }}
    .details {{ margin: 1.5rem auto; text-align: left; width: fit-content; }}
  </style>
</head>
<body>
  <main>
    <h1>{safe_name}</h1>
    <p>{safe_title}</p>
    <p>Scan this code to view or save my contact details.</p>
    <img src="qr.png" alt="Business card QR code for {safe_name}">
    <p><a href="qr.png" download="business-card-qr.png">Download QR code (PNG)</a></p>
    <div class="details">
      <p><strong>Email:</strong> {safe_email}</p>
      <p><strong>Phone:</strong> {safe_phone}</p>
    </div>
  </main>
</body>
</html>
""",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
