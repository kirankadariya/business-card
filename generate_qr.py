import html
import os
from pathlib import Path

import qrcode


MAX_CONTENT_LENGTH = 4096
OUTPUT_DIR = Path("site")


def main():
    content = os.environ.get("QR_CONTENT", "")
    if not content.strip():
        raise SystemExit("QR_CONTENT must contain text, a URL, or vCard data.")
    if len(content) > MAX_CONTENT_LENGTH:
        raise SystemExit(f"QR_CONTENT must be at most {MAX_CONTENT_LENGTH} characters.")

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    code = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=10,
        border=4,
    )
    code.add_data(content)
    code.make(fit=True)
    code.make_image(fill_color="black", back_color="white").save(OUTPUT_DIR / "qr.png")

    safe_content = html.escape(content)
    (OUTPUT_DIR / "index.html").write_text(
        f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Your QR code</title>
  <style>
    body {{ font: 16px/1.5 system-ui, sans-serif; margin: 0; padding: 2rem 1rem; background: #f4f6f8; color: #17202a; }}
    main {{ max-width: 34rem; margin: 2rem auto; padding: 2rem; text-align: center; background: white; border-radius: 1rem; box-shadow: 0 0.5rem 2rem #17202a18; }}
    img {{ display: block; width: min(100%, 22rem); height: auto; margin: 1rem auto; }}
    pre {{ overflow-wrap: anywhere; white-space: pre-wrap; text-align: left; padding: 1rem; background: #f4f6f8; border-radius: 0.5rem; }}
    a {{ display: inline-block; padding: 0.7rem 1rem; color: white; background: #0969da; border-radius: 0.5rem; text-decoration: none; }}
  </style>
</head>
<body>
  <main>
    <h1>Your QR code</h1>
    <img src="qr.png" alt="QR code for the submitted content">
    <p><a href="qr.png" download="qr.png">Download QR code (PNG)</a></p>
    <h2>Encoded content</h2>
    <pre>{safe_content}</pre>
  </main>
</body>
</html>
""",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
