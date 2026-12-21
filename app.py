"""EasyStock marketing website (Flask + Jinja). The product itself lives at APP_URL."""
import hashlib
import os
from datetime import date
from urllib.parse import quote

from flask import Flask, Response, render_template, url_for

app = Flask(__name__)
app.config["SEND_FILE_MAX_AGE_DEFAULT"] = 31536000  # safe: asset() adds a content hash to every URL

# ---- Edit these in one place ------------------------------------------------
SITE_URL = os.environ.get("SITE_URL", "https://easystock.co.ke").rstrip("/")
APP_URL = os.environ.get("APP_URL", "https://app.easystock.co.ke/register").rstrip("/")
APP_DOWNLOAD_LINK = os.environ.get("APP_DOWNLOAD_LINK", "https://play.google.com/store/apps/details?id=co.median.android.zejpmj").rstrip("/")
PLAY_STORE_URL = os.environ.get("PLAY_STORE_URL", "https://play.google.com/store/apps/details?id=co.median.android.zejpmj").rstrip("/")
WHATSAPP_NUMBER = "254105565532"          # international format, no + or spaces
PHONE_DISPLAY = "0105 56 55 32"
COMPANY = "Mobiclick Systems"                 # shown in the footer, same as inside the app
LAST_UPDATED = "29 November 2026"          # privacy + terms pages

# Prices in KES. "list_price" is the price if you paid month by month for the same period.
PLANS = [
    {"name": "SOLO",       "shops": 1,  "months": 1, "price": 1500, "list_price": 1500},
    {"name": "DUO",        "shops": 2,  "months": 1, "price": 2000, "list_price": 3000},
    {"name": "TRIO",       "shops": 3,  "months": 1, "price": 2500, "list_price": 4500},
    {"name": "GROWTH",     "shops": 4,  "months": 1, "price": 3000, "list_price": 6000},
    {"name": "SCALE",      "shops": 5,  "months": 1, "price": 3500, "list_price": 7500},
    {"name": "ENTERPRISE", "shops": 10, "months": 1, "price": 5000, "list_price": 15000},
]
for _p in PLANS:
    _p["per_month"] = round(_p["price"] / _p["months"])
    _p["save"] = _p["list_price"] - _p["price"]
TRIAL_DAYS = 7

SHOP_TYPES = [
    "Wines & spirits / bar", "Pharmacy / chemist", "Agrovet", "Hardware", "Butchery",
    "General shop", "Auto spare parts", "Boutique", "Car dealer", "Cosmetic & beauty",
    "Petrol station", "Green grocery",
]

_asset_hashes = {}


def asset(filename):
    """URL for a static file with a content hash, so browsers re-download it only when it changes."""
    if filename not in _asset_hashes:
        path = os.path.join(app.static_folder, filename)
        try:
            with open(path, "rb") as f:
                _asset_hashes[filename] = hashlib.md5(f.read()).hexdigest()[:10]
        except OSError:
            _asset_hashes[filename] = "0"
    return url_for("static", filename=filename, v=_asset_hashes[filename])


def whatsapp_link(message="Hi, I would like to know more about EasyStock."):
    return f"https://wa.me/{WHATSAPP_NUMBER}?text={quote(message)}"


@app.context_processor
def inject_globals():
    return {
        "asset": asset,
        "whatsapp_link": whatsapp_link,
        "SITE_URL": SITE_URL,
        "APP_URL": APP_URL,
        "APP_DOWNLOAD_LINK": APP_DOWNLOAD_LINK,
        "PHONE_DISPLAY": PHONE_DISPLAY,
        "WHATSAPP_NUMBER": WHATSAPP_NUMBER,
        "COMPANY": COMPANY,
        "LAST_UPDATED": LAST_UPDATED,
        "PLANS": PLANS,
        "TRIAL_DAYS": TRIAL_DAYS,
        "SHOP_TYPES": SHOP_TYPES,
        "year": date.today().year,
    }


@app.after_request
def add_headers(response):
    response.headers.setdefault("X-Content-Type-Options", "nosniff")
    response.headers.setdefault("Referrer-Policy", "strict-origin-when-cross-origin")
    if response.mimetype == "text/html":
        response.headers.setdefault("Cache-Control", "public, max-age=300")
    return response


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/features")
def features():
    return render_template("features.html")


@app.route("/pricing")
def pricing():
    return render_template("pricing.html")


@app.route("/privacy")
def privacy():
    return render_template("privacy.html")


@app.route("/terms")
def terms():
    return render_template("terms.html")


@app.route("/robots.txt")
def robots():
    return Response(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n", mimetype="text/plain")


@app.route("/sitemap.xml")
def sitemap():
    urls = ["/", "/features", "/pricing", "/privacy", "/terms"]
    body = "".join(f"<url><loc>{SITE_URL}{u}</loc></url>" for u in urls)
    xml = f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{body}</urlset>'
    return Response(xml, mimetype="application/xml")


@app.errorhandler(404)
def not_found(_error):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=True, port=5001)
