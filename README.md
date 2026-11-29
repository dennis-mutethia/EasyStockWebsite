# EasyStock website

Marketing site for EasyStock. Python Flask and Jinja templates, no database. The product itself runs at `https://app.easystock.co.ke`.

## Pages
`/` home, `/features`, `/pricing`, `/privacy`, `/terms`, plus `/sitemap.xml` and `/robots.txt`.

## Things you will want to edit
- `app.py` top section: site and app URLs, WhatsApp number, phone, company name, **plan prices** (`PLANS`), shop types.
- `templates/home.html`: the line "Already running in 20+ shops across Kenya." in the hero. Remove it or update the number.
- `templates/privacy.html` and `templates/terms.html` are plain-language drafts. Have them checked by a lawyer before you rely on them.
- `static/img/app-*.webp` are screenshots of the app with sample data. Replace them whenever the app's look changes (520 px wide, WebP).

## Run it locally
```
pip install -r requirements.txt
python app.py        # http://127.0.0.1:5001
```

## Deploy on Vercel
1. Create a new GitHub repository (for example `easystock-website`) and upload these files to its root.
2. In Vercel: Add New > Project > import that repository. Framework preset: Other. Deploy.
3. Project > Settings > Domains: add `easystock.co.ke` and `www.easystock.co.ke`. Vercel shows the exact DNS records to create at your domain registrar. Use those.
4. Keep `app.easystock.co.ke` pointed at your existing app project (add that domain in the app project's settings).

Optional environment variables (Settings > Environment Variables): `SITE_URL`, `APP_URL`. Defaults are `https://easystock.co.ke` and `https://app.easystock.co.ke`.

## Notes
- Static files get a content hash in their URL, so browsers always load the latest CSS and images after you deploy.
- Fonts (Bricolage Grotesque and Figtree) load from Google Fonts. The site falls back to system fonts if they do not load.
- The "Download Android app" links point to `APP_URL/download/android`, the same page your app already serves.
