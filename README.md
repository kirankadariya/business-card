# Business Card QR Code Generator

Generate a plain-text business-card QR code with Python and publish it to GitHub Pages. Each run replaces the currently published business card.

## Generate and deploy

1. Open the repository's **Actions** tab and select **Build and deploy QR code**.
2. Choose **Run workflow** and enter the name, email address, phone number, and job title or profession.
3. Run the workflow. When it succeeds, view the QR code at <https://kirankadariya.github.io/business-card/> or download `qr.png` from the page.

Scanning the QR code with a compatible phone camera or QR reader displays the title, name, phone number, and email as readable text.

The first deployment may require enabling **Settings → Pages → Build and deployment → Source → GitHub Actions**. The workflow builds a static page and vCard QR image using Python, then publishes them with GitHub Pages. GitHub Pages cannot host a running Python web server, so generation is started from the Actions form.

## Run the generator locally

```bash
python -m pip install -r requirements.txt
CARD_NAME="Jane Doe" CARD_EMAIL="jane@example.com" CARD_PHONE="+15551234567" CARD_TITLE="Financial profession" python generate_qr.py
```

The generated `site/` folder contains `index.html` and `qr.png`.
