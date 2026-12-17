# Pariwar Mart landing page

This folder contains a simple mobile-friendly landing page for Pariwar Mart and a script to generate a static QR code after your GitHub Pages URL is known.

## Included files

- `index.html` — the landing page with WhatsApp, Instagram and Google review links.
- `generate_qr.py` — creates a PNG and SVG static QR code for your published page URL.
- `requirements.txt` — Python package needed by the QR generator.

## Publish free with GitHub Pages

1. Sign in at https://github.com/ or create a free account.
2. Create a **Public** repository named `pariwar-mart-links`.
3. Upload `index.html` from this folder to the repository's top level (root).
4. Open the repository's **Settings → Pages**.
5. Under **Build and deployment**, choose **Deploy from a branch**.
6. Select branch **main** and folder **/(root)**, then Save.
7. Wait for GitHub Pages to finish publishing. Your site URL will look like:
   `https://YOUR-GITHUB-USERNAME.github.io/pariwar-mart-links/`
8. Open that URL on your phone and test all three buttons.

## Generate the static QR code

Only after the site is published, run:

```bash
python -m pip install -r requirements.txt
python generate_qr.py "https://github.com/shoppariwarmart-dotcom/pariwar-mart-links.git"
```

This creates:
- `pariwar-mart-qr.png`
- `pariwar-mart-qr.svg`

The QR code is static and has no built-in expiry or subscription. It encodes your GitHub Pages URL directly. The page remains available while the GitHub repository and Pages hosting remain enabled and the URL is unchanged.

## Important

- Keep the repository public for the standard free GitHub Pages setup.
- Do not rename the repository or change your GitHub username after printing the QR code, because that changes the site URL.
- If you edit the three destination links later, update `index.html` and publish the changes. The printed QR code can stay the same as long as the landing page URL stays the same.
- Scan-test the final printed QR code before printing in bulk. Use a high-contrast print and leave a clear white margin around it.
