# Business Card QR Code Generator

Generate a QR code with Python and publish it to GitHub Pages. Each run replaces the currently published QR code.

## Generate and deploy

1. Open the repository's **Actions** tab and select **Build and deploy QR code**.
2. Choose **Run workflow**, enter text, a URL, or vCard content, then run it.
3. When the workflow succeeds, view the QR code at <https://kirankadariya.github.io/business-card/> or download `qr.png` from the page.

For a contact card, enter vCard text such as:

```text
BEGIN:VCARD
VERSION:3.0
FN:Jane Doe
TEL:+15551234567
EMAIL:jane@example.com
END:VCARD
```

The first deployment may require enabling **Settings → Pages → Build and deployment → Source → GitHub Actions**. The workflow builds a static page and QR image using Python, then publishes them with GitHub Pages. GitHub Pages cannot host a running Python web server, so generation is started from the Actions form.

## Run the generator locally

```bash
python -m pip install -r requirements.txt
QR_CONTENT="https://example.com" python generate_qr.py
```

The generated `site/` folder contains `index.html` and `qr.png`.
