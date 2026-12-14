"""Enregistre les réponses du questionnaire TIA et les affiche sur une page protégée.

  POST /api/questionnaire     enregistre une réponse
  POST /api/chat              assistant Overline (relais vers Groq, clé dans /data/groq.json)
  GET  /admin/                liste des réponses (mot de passe)
  GET  /admin/export.csv      toutes les réponses pour Excel (mot de passe)

Choisir ou changer le mot de passe :  python server.py mot-de-passe
Aucune dépendance : bibliothèque standard uniquement.
"""
import base64
import csv
import getpass
import hashlib
import hmac
import html
import io
import json
import os
import secrets
import sqlite3
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import chat
from questions import FIELDS, SECTIONS

DATA = os.environ.get("DATA_DIR", "/data")
USER = "overline"
MAX_BODY = 30_000
MAX_PER_HOUR = 60  # envois acceptés par heure, tous visiteurs confondus

login_lock = threading.Lock()
recent = []
recent_lock = threading.Lock()


def database():
    db = sqlite3.connect(os.path.join(DATA, "reponses.db"), timeout=10)
    db.execute("CREATE TABLE IF NOT EXISTS reponses (id INTEGER PRIMARY KEY, date TEXT, lang TEXT, answers TEXT)")
    return db


def clean(answers):
    """Ne garde que les champs connus, avec des valeurs valides."""
    if not isinstance(answers, dict):
        return None
    out = {}
    for f in FIELDS:
        value = answers.get(f["id"])
        keys = [k for k, _ in f["options"]]
        if f["kind"] == "many":
            chosen = [k for k in keys if isinstance(value, list) and k in value]
            if chosen:
                out[f["id"]] = chosen
        elif isinstance(value, str) and value.strip():
            if f["kind"] == "one" and value not in keys:
                continue
            out[f["id"]] = value.strip()[:2000]
        if f["required"] and f["id"] not in out:
            return None
    return out


def text_of(f, value):
    """Réponse lisible, en français."""
    if value is None:
        return ""
    names = {k: label[0] for k, label in f["options"]}
    if f["kind"] == "many":
        return ", ".join(names.get(v, v) for v in value)
    return names.get(value, value) if f["kind"] == "one" else value


def rows():
    db = database()
    try:
        found = db.execute("SELECT id, date, lang, answers FROM reponses ORDER BY id DESC").fetchall()
    finally:
        db.close()
    return [(i, d, lang, json.loads(a)) for i, d, lang, a in found]


# --- mot de passe ---------------------------------------------------------

def hash_password(password, salt):
    return hashlib.pbkdf2_hmac("sha256", password.encode(), bytes.fromhex(salt), 300_000).hex()


def save_password(password):
    salt = secrets.token_hex(16)
    path = os.path.join(DATA, "admin.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump({"salt": salt, "hash": hash_password(password, salt)}, f)
    os.chmod(path, 0o600)


def stored_password():
    try:
        with open(os.path.join(DATA, "admin.json"), encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return None


def password_ok(header, stored):
    try:
        scheme, token = header.split(" ", 1)
        user, password = base64.b64decode(token).decode().split(":", 1)
    except (ValueError, UnicodeDecodeError):
        return False
    if scheme.lower() != "basic":
        return False
    # un essai à la fois, avec une pause après un échec : freine les essais en série
    with login_lock:
        good = hmac.compare_digest(hash_password(password, stored["salt"]), stored["hash"]) and user.lower() == USER
        if not good:
            time.sleep(1)
    return good


# --- pages ----------------------------------------------------------------

STYLE = """
body{margin:0;font:16px/1.55 system-ui,'Segoe UI',sans-serif;background:#f4f6f8;color:#252b30}
header{background:#252b30;color:#fff;padding:18px 0}
.wrap{width:min(900px,100% - 32px);margin:0 auto}
header .wrap{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap}
h1{font-size:1.25rem;margin:0}
header a{color:#fff;background:#0e7490;padding:10px 16px;border-radius:8px;text-decoration:none;font-weight:600}
main{padding:24px 0 64px}
details{background:#fff;border:1px solid #cbd5dc;border-radius:12px;margin-top:14px}
summary{cursor:pointer;padding:16px 20px;display:flex;flex-wrap:wrap;gap:4px 18px;align-items:baseline}
summary b{font-size:1.1rem;color:#075985}
summary span{color:#4b5a6b}
.body{padding:0 20px 20px}
h2{font-size:1rem;color:#075985;border-bottom:1px solid #cbd5dc;padding-bottom:6px;margin:22px 0 10px}
dt{color:#4b5a6b;font-size:.92rem;margin-top:12px}
dd{margin:2px 0 0;font-weight:600;white-space:pre-wrap;overflow-wrap:anywhere}
dd.empty{color:#94a3b8;font-weight:400}
@media print{header a{display:none}details{break-inside:avoid}}
"""


def admin_page():
    found = rows()
    cards = []
    for _, date, lang, answers in found:
        sections = []
        for title, fields in SECTIONS:
            lines = []
            for f in fields:
                value = html.escape(text_of(f, answers.get(f["id"])))
                number = f'{f["number"]}. ' if f["number"] else ""
                answer = f'<dd dir="auto">{value}</dd>' if value else '<dd class="empty">Sans réponse</dd>'
                lines.append(f'<dt>{number}{html.escape(f["label"][0])}</dt>{answer}')
            sections.append(f'<h2>{html.escape(title[0])}</h2><dl>{"".join(lines)}</dl>')
        e = {k: html.escape(str(answers.get(k, ""))) for k in ("company", "name", "phone")}
        cards.append(
            f'<details><summary><b dir="auto">{e["company"]}</b><span dir="auto">{e["name"]}</span>'
            f'<span dir="ltr">{e["phone"]}</span><span>{html.escape(date)} ({html.escape(lang)})</span></summary>'
            f'<div class="body">{"".join(sections)}</div></details>'
        )
    count = f"{len(found)} réponse" + ("s" if len(found) > 1 else "")
    body = "".join(cards) or "<p>Aucune réponse pour le moment.</p>"
    return (
        '<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        f"<title>Réponses au questionnaire | Overline</title><style>{STYLE}</style></head><body>"
        f'<header><div class="wrap"><h1>Questionnaire TIA : {count}</h1>'
        '<a href="/admin/export.csv">Télécharger pour Excel</a></div></header>'
        f'<main class="wrap">{body}</main></body></html>'
    )


def cell(value):
    """Évite qu'Excel exécute une réponse commençant comme une formule."""
    return "'" + value if value[:1] in ("=", "+", "-", "@", "\t", "\r") else value


def export_csv():
    out = io.StringIO()
    writer = csv.writer(out, delimiter=";")
    writer.writerow(["Date", "Langue"] + [f["label"][0] for f in FIELDS])
    for _, date, lang, answers in rows():
        writer.writerow([date, lang] + [cell(text_of(f, answers.get(f["id"]))) for f in FIELDS])
    return "﻿" + out.getvalue()


# --- serveur --------------------------------------------------------------

class Handler(BaseHTTPRequestHandler):
    timeout = 15

    def reply(self, status, body, kind="text/plain; charset=utf-8", headers=()):
        data = body.encode()
        self.send_response(status)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Robots-Tag", "noindex, nofollow")
        for name, value in headers:
            self.send_header(name, value)
        self.end_headers()
        self.wfile.write(data)

    def client_ip(self):
        # derrière le proxy, la dernière adresse de X-Forwarded-For est celle ajoutée par lui
        forwarded = self.headers.get("X-Forwarded-For", "").split(",")[-1].strip()
        return forwarded or self.client_address[0]

    def do_chat(self):
        try:
            size = int(self.headers.get("Content-Length", ""))
        except ValueError:
            return self.reply(411, "taille manquante")
        if not 0 < size <= MAX_BODY:
            return self.reply(413, "trop grand")
        if "application/json" not in self.headers.get("Content-Type", ""):
            return self.reply(415, "format refusé")
        try:
            data = json.loads(self.rfile.read(size))
            if not isinstance(data, dict):
                raise ValueError
        except ValueError:
            return self.reply(400, "demande invalide")
        status, body = chat.answer(data, self.client_ip())
        self.reply(status, json.dumps(body, ensure_ascii=False), "application/json; charset=utf-8")

    def do_POST(self):
        if self.path == "/api/chat":
            return self.do_chat()
        if self.path != "/api/questionnaire":
            return self.reply(404, "introuvable")
        try:
            size = int(self.headers.get("Content-Length", ""))
        except ValueError:
            return self.reply(411, "taille manquante")
        if not 0 < size <= MAX_BODY:
            return self.reply(413, "trop grand")
        if "application/json" not in self.headers.get("Content-Type", ""):
            return self.reply(415, "format refusé")
        try:
            data = json.loads(self.rfile.read(size))
            answers = clean(data["answers"])
            lang = data.get("lang") if data.get("lang") in ("fr", "en", "ar") else "fr"
        except (ValueError, KeyError, TypeError, AttributeError):
            return self.reply(400, "demande invalide")
        if data.get("website"):  # champ invisible : seul un robot le remplit
            return self.reply(200, "ok")
        if answers is None:
            return self.reply(400, "champs obligatoires manquants")
        with recent_lock:
            now = time.time()
            recent[:] = [t for t in recent if now - t < 3600]
            if len(recent) >= MAX_PER_HOUR:
                return self.reply(429, "trop d'envois, réessayez plus tard")
            recent.append(now)
        db = database()
        try:
            with db:
                db.execute(
                    "INSERT INTO reponses (date, lang, answers) VALUES (?, ?, ?)",
                    (time.strftime("%d/%m/%Y %H:%M", time.gmtime()), lang, json.dumps(answers, ensure_ascii=False)),
                )
        finally:
            db.close()
        self.reply(200, "ok")

    def do_GET(self):
        path = self.path.split("?")[0]
        if path == "/admin":
            return self.reply(301, "", headers=[("Location", "https://overline.site/admin/")])
        if path not in ("/admin/", "/admin/export.csv"):
            return self.reply(404, "introuvable")
        # le mot de passe ne doit jamais circuler en clair
        if self.headers.get("X-Forwarded-Proto") != "https":
            return self.reply(403, "Ouvrez https://overline.site/admin/")
        stored = stored_password()
        if stored is None:
            return self.reply(503, "Le mot de passe de cette page n'est pas encore défini.")
        header = self.headers.get("Authorization", "")
        if not header or not password_ok(header, stored):
            return self.reply(401, "Mot de passe requis.", headers=[("WWW-Authenticate", 'Basic realm="Overline", charset="UTF-8"')])
        if path == "/admin/":
            return self.reply(200, admin_page(), "text/html; charset=utf-8", [
                ("Content-Security-Policy", "default-src 'none'; style-src 'unsafe-inline'"),
            ])
        self.reply(200, export_csv(), "text/csv; charset=utf-8", [
            ("Content-Disposition", 'attachment; filename="reponses-tia.csv"'),
        ])


def choose_password():
    print(f"Nom d'utilisateur de la page : {USER}")
    first = getpass.getpass("Nouveau mot de passe (10 caractères minimum) : ")
    if len(first) < 10:
        sys.exit("Trop court : rien n'a été changé.")
    if getpass.getpass("Retapez le mot de passe : ") != first:
        sys.exit("Les deux saisies sont différentes : rien n'a été changé.")
    save_password(first)
    print("Mot de passe enregistré. Ouvrez https://overline.site/admin/")


if __name__ == "__main__":
    if sys.argv[1:] == ["mot-de-passe"]:
        choose_password()
    else:
        database().close()
        ThreadingHTTPServer(("0.0.0.0", int(os.environ.get("PORT", "8000"))), Handler).serve_forever()
