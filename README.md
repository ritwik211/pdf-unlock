# PDF Unlocker

A simple, privacy-first web tool to remove passwords from PDF files you own.

**Files are processed in memory and deleted immediately — never stored.**

[![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com/deploy)

---

## Features

- Upload a password-protected PDF
- Enter the password
- Download an unlocked copy instantly
- 50 MB file size limit
- Zero file storage — processed and discarded immediately

## Tech Stack

- **Backend:** Python · FastAPI · pikepdf
- **Frontend:** Vanilla HTML/CSS/JS · Tailwind CSS
- **Deploy:** Render (one-click)

## Local Development

```bash
git clone https://github.com/YOUR_USERNAME/pdf-unlock
cd pdf-unlock

pip install -r requirements.txt
uvicorn main:app --reload
```

Open [http://localhost:8000](http://localhost:8000).

## Deploy to Render

1. Push this repo to GitHub
2. Go to [render.com](https://render.com) → New → Web Service
3. Connect your GitHub repo
4. Render auto-detects `render.yaml` — click **Deploy**

That's it. You'll get a public URL like `https://pdf-unlock.onrender.com`.

## Monetization (future)

Ideas to add a revenue layer:
- **Pay-what-you-want** via Stripe Payment Link (add a donate button)
- **Rate limiting** — free tier (N files/day), paid tier via Stripe Billing
- **Buy Me a Coffee** widget for one-click tips

## License

MIT
