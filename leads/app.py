#!/usr/bin/env python3
"""Leads API — Algoritmo Vivo / Mavix.
Stdlib-only: ThreadingHTTPServer + SQLite. Sem dependencias externas.

Endpoints:
  POST /api/leads        salva lead (publico, honeypot + rate limit leve)
  POST /api/login        autentica (env ADMIN_USER/ADMIN_PASS) -> {token}
  GET  /api/leads        lista (Bearer) ?site=&q=&from=&to=&limit=
  GET  /api/leads.csv    exporta CSV (Bearer), mesmos filtros
  GET  /api/health       status
"""
import csv
import hashlib
import io
import json
import os
import re
import secrets
import sqlite3
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

DB_PATH = os.environ.get("DB_PATH", "/data/leads.db")
ADMIN_USER = os.environ.get("ADMIN_USER", "")
ADMIN_PASS = os.environ.get("ADMIN_PASS", "")
TOKEN_TTL = 12 * 3600  # 12h
ALLOWED_SITES = {"algo", "mavix"}
MAX_BODY = 32 * 1024

# Notificação de lead novo via TeleBrand (WhatsApp)
TELEBRAND_URL = os.environ.get("TELEBRAND_URL", "").rstrip("/")  # ex.: https://api.voipsimples.com.br
TELEBRAND_TOKEN = os.environ.get("TELEBRAND_TOKEN", "")
NOTIFY_NUMBER = os.environ.get("NOTIFY_NUMBER", "")  # ddi+ddd+numero, só dígitos

# OpenAI Conversions API (server-to-server) — deduplica com o pixel via event_id
OAI_CAPI_KEY = os.environ.get("OAI_CAPI_KEY", "")
OAI_PIXEL_ID = os.environ.get("OAI_PIXEL_ID", "")
SITE_DOMAINS = {"algo": "algoritmovivo.com.br", "mavix": "mavix-ai.com.br"}


def _sha256(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def _norm_phone(p):
    """BR: só dígitos, sem '+', sem zeros à esquerda, com código do país."""
    d = re.sub(r"\D", "", p or "").lstrip("0")
    if d and not d.startswith("55") and len(d) <= 11:
        d = "55" + d
    return d if 8 <= len(d) <= 15 else ""


def send_capi_lead(site, event_id, oppref, obref, page, email, telefone, ip, ua):
    """POST server-side do lead_created pro OpenAI CAPI. Thread — nunca bloqueia."""
    if not (OAI_CAPI_KEY and OAI_PIXEL_ID):
        return
    import urllib.request

    def _send():
        try:
            domain = SITE_DOMAINS.get(site, SITE_DOMAINS["algo"])
            path = page if (page or "").startswith("/") else "/"
            user = {"ip_address": ip, "user_agent": ua, "countries": ["BR"]}
            if obref:
                user["obref"] = obref
            if email:
                user["emails_sha256"] = [_sha256(email.strip().lower())]
            ph = _norm_phone(telefone)
            if ph:
                user["phone_numbers_sha256"] = [_sha256(ph)]
            event = {
                "id": event_id or f"lead_{secrets.token_hex(8)}",
                "type": "lead_created",
                "timestamp_ms": int(time.time() * 1000),
                "source_url": f"https://{domain}{path}",
                "action_source": "web",
                "user": user,
                "data": {"type": "customer_action"},
            }
            if oppref:
                event["oppref"] = oppref
            req = urllib.request.Request(
                f"https://bzr.openai.com/v1/events?pid={OAI_PIXEL_ID}",
                data=json.dumps({
                    "integration_source": "algoritmovivo_site",
                    "events": [event],
                }).encode("utf-8"),
                headers={
                    "Content-Type": "application/json",
                    "Authorization": f"Bearer {OAI_CAPI_KEY}",
                },
                method="POST",
            )
            urllib.request.urlopen(req, timeout=10).read()
        except Exception as e:
            print(f"[capi] falhou: {e}", flush=True)

    threading.Thread(target=_send, daemon=True).start()


def notify_lead(site, origem, fonte, nome, email, empresa, segmento, mensagem, page):
    """Dispara WhatsApp pro gestor quando entra lead. Roda em thread — nunca bloqueia."""
    if not (TELEBRAND_URL and TELEBRAND_TOKEN and NOTIFY_NUMBER):
        return
    import urllib.request

    def _send():
        try:
            linhas = [
                f"🔔 *Novo lead — {site}*",
                f"Origem: {origem} · Fonte: {fonte}",
            ]
            if nome: linhas.append(f"Nome: {nome}")
            if email: linhas.append(f"E-mail: {email}")
            if empresa: linhas.append(f"Empresa: {empresa}")
            if segmento: linhas.append(f"Perfil: {segmento}")
            if page: linhas.append(f"Página: {page}")
            if mensagem: linhas.append(f"Msg: {mensagem[:300]}")
            payload = json.dumps({
                "number": NOTIFY_NUMBER,
                "openTicket": "0",
                "queueId": "0",
                "body": "\n".join(linhas),
            }).encode("utf-8")
            req = urllib.request.Request(
                f"{TELEBRAND_URL}/api/messages/send",
                data=payload,
                headers={
                    "Content-Type": "application/json",
                    "Authorization": f"Bearer {TELEBRAND_TOKEN}",
                },
                method="POST",
            )
            urllib.request.urlopen(req, timeout=10).read()
        except Exception as e:
            print(f"[notify] falhou: {e}", flush=True)

    threading.Thread(target=_send, daemon=True).start()

os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
db = sqlite3.connect(DB_PATH, check_same_thread=False)
db.row_factory = sqlite3.Row
db.execute(
    """CREATE TABLE IF NOT EXISTS leads(
       id INTEGER PRIMARY KEY AUTOINCREMENT,
       created_at TEXT DEFAULT (datetime('now','localtime')),
       site TEXT, nome TEXT, email TEXT, telefone TEXT, empresa TEXT,
       segmento TEXT, mensagem TEXT, origem TEXT, page TEXT, lang TEXT,
       ip TEXT, ua TEXT)"""
)
db.execute("CREATE TABLE IF NOT EXISTS tokens(token TEXT PRIMARY KEY, expires REAL)")
db.execute(
    """CREATE TABLE IF NOT EXISTS pageviews(
       id INTEGER PRIMARY KEY AUTOINCREMENT,
       created_at TEXT DEFAULT (datetime('now','localtime')),
       site TEXT, page TEXT, referrer TEXT, fonte TEXT, ip_h TEXT, ua TEXT)"""
)
db.execute("CREATE INDEX IF NOT EXISTS idx_pv_ts ON pageviews(created_at)")
db.execute("CREATE INDEX IF NOT EXISTS idx_pv_site ON pageviews(site)")
db.commit()
# Migração: colunas de atribuição (origem do tráfego)
_existing = {r[1] for r in db.execute("PRAGMA table_info(leads)").fetchall()}
for col in ("utm_source", "utm_medium", "utm_campaign", "referrer", "landing", "fonte",
            "event_id", "oppref", "obref"):
    if col not in _existing:
        db.execute(f"ALTER TABLE leads ADD COLUMN {col} TEXT")
db.commit()
db_lock = threading.Lock()


def derive_fonte(utm_source, referrer):
    """Resolve uma fonte amigável a partir de utm_source ou domínio do referrer."""
    raw = f"{utm_source} {referrer}".lower()
    rules = [
        (("chatgpt", "openai"), "ChatGPT"),
        (("instagram", "l.instagram"), "Instagram"),
        (("facebook", "fb.com", "l.facebook", "fbclid"), "Facebook"),
        (("linkedin",), "LinkedIn"),
        (("google",), "Google"),
        (("bing",), "Bing"),
        (("t.co", "twitter", "x.com"), "X/Twitter"),
        (("youtube",), "YouTube"),
        (("tiktok",), "TikTok"),
        (("whatsapp", "wa.me"), "WhatsApp"),
        (("mail", "email"), "E-mail"),
    ]
    for keys, name in rules:
        if any(k in raw for k in keys):
            return name
    if utm_source:
        return utm_source[:40]
    if referrer:
        return referrer[:40]
    return "Direto"

login_fails = {}  # ip -> [timestamps]

BOT_UA = re.compile(
    r"bot|crawl|spider|slurp|curl|wget|python|httpclient|headless|"
    r"pingdom|uptime|lighthouse|monitor|scanner|preview|facebookexternal",
    re.I,
)


def clean(v, n=500):
    if v is None:
        return ""
    return str(v).strip()[:n]


def check_token(tok):
    if not tok:
        return False
    with db_lock:
        row = db.execute("SELECT expires FROM tokens WHERE token=?", (tok,)).fetchone()
        if not row:
            return False
        if row[0] < time.time():
            db.execute("DELETE FROM tokens WHERE token=?", (tok,))
            db.commit()
            return False
    return True


class H(BaseHTTPRequestHandler):
    server_version = "leads-api/1.0"

    def log_message(self, fmt, *args):
        pass

    # ---------- helpers ----------
    def _send(self, code, body=b"", ctype="application/json; charset=utf-8"):
        if isinstance(body, str):
            body = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _json(self, code, obj):
        self._send(code, json.dumps(obj, ensure_ascii=False))

    def _body(self):
        try:
            length = int(self.headers.get("Content-Length") or 0)
        except ValueError:
            return None
        if length <= 0 or length > MAX_BODY:
            return None
        try:
            return json.loads(self.rfile.read(length).decode("utf-8"))
        except (json.JSONDecodeError, UnicodeDecodeError):
            return None

    def _ip(self):
        xff = self.headers.get("X-Forwarded-For", "")
        return (xff.split(",")[0].strip() if xff else self.client_address[0])[:45]

    def _authed(self):
        auth = self.headers.get("Authorization", "")
        if auth.startswith("Bearer "):
            return check_token(auth[7:].strip())
        return False

    # ---------- routes ----------
    def do_POST(self):
        path = urlparse(self.path).path
        if path == "/api/leads":
            return self._post_lead()
        if path == "/api/login":
            return self._login()
        if path == "/api/pv":
            return self._post_pv()
        return self._json(404, {"ok": False, "error": "not_found"})

    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path
        if path == "/api/health":
            return self._json(200, {"ok": True})
        if path in ("/api/leads", "/api/leads.csv"):
            return self._get_leads(parse_qs(parsed.query), csv_mode=(path.endswith(".csv")))
        if path == "/api/stats":
            return self._get_stats(parse_qs(parsed.query))
        return self._json(404, {"ok": False, "error": "not_found"})

    def _post_lead(self):
        data = self._body()
        if not isinstance(data, dict):
            return self._json(400, {"ok": False, "error": "invalid_body"})
        # honeypot: campo "website" preenchido = bot -> finge sucesso
        if clean(data.get("website")):
            return self._json(200, {"ok": True})
        site = clean(data.get("site"), 20) or "algo"
        if site not in ALLOWED_SITES:
            site = "algo"
        nome = clean(data.get("nome"), 120)
        email = clean(data.get("email"), 200)
        telefone = clean(data.get("telefone"), 40)
        mensagem = clean(data.get("mensagem"), 2000)
        origem = clean(data.get("origem"), 40) or "formulario"
        if not (nome or email or telefone or mensagem):
            return self._json(400, {"ok": False, "error": "empty_lead"})
        utm_source = clean(data.get("utm_source"), 60)
        referrer = clean(data.get("referrer"), 120)
        event_id = clean(data.get("event_id"), 80)
        oppref = clean(data.get("oppref"), 200)
        obref = clean(data.get("obref"), 200)
        ip = self._ip()
        ua = clean(self.headers.get("User-Agent"), 300)
        with db_lock:
            db.execute(
                """INSERT INTO leads(site,nome,email,telefone,empresa,segmento,
                   mensagem,origem,page,lang,ip,ua,
                   utm_source,utm_medium,utm_campaign,referrer,landing,fonte,
                   event_id,oppref,obref)
                   VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                (
                    site, nome, email, telefone,
                    clean(data.get("empresa"), 200),
                    clean(data.get("segmento"), 80),
                    mensagem, origem,
                    clean(data.get("page"), 200),
                    clean(data.get("lang"), 5),
                    ip, ua,
                    utm_source,
                    clean(data.get("utm_medium"), 60),
                    clean(data.get("utm_campaign"), 80),
                    referrer,
                    clean(data.get("landing"), 200),
                    derive_fonte(utm_source, referrer),
                    event_id, oppref, obref,
                ),
            )
            db.commit()
        notify_lead(
            site, origem, derive_fonte(utm_source, referrer),
            nome, email, clean(data.get("empresa"), 200),
            clean(data.get("segmento"), 80), mensagem,
            clean(data.get("page"), 200),
        )
        send_capi_lead(
            site, event_id, oppref, obref,
            clean(data.get("page"), 200), email, telefone, ip, ua,
        )
        return self._json(200, {"ok": True})

    def _post_pv(self):
        """Pageview anônimo — sem cookie, IP só entra hasheado. Roba em bots."""
        ua = clean(self.headers.get("User-Agent"), 300)
        if not ua or BOT_UA.search(ua):
            return self._json(200, {"ok": True})
        data = self._body()
        if not isinstance(data, dict):
            return self._json(200, {"ok": True})
        site = clean(data.get("site"), 20)
        if site not in ALLOWED_SITES:
            return self._json(200, {"ok": True})
        utm_source = clean(data.get("utm_source"), 60)
        referrer = clean(data.get("referrer"), 120)
        ip_h = hashlib.sha256(f"{self._ip()}|{ua}".encode()).hexdigest()[:16]
        with db_lock:
            db.execute(
                "INSERT INTO pageviews(site,page,referrer,fonte,ip_h,ua) VALUES(?,?,?,?,?,?)",
                (
                    site,
                    clean(data.get("page"), 200),
                    referrer,
                    derive_fonte(utm_source, referrer),
                    ip_h,
                    ua,
                ),
            )
            db.commit()
        return self._json(200, {"ok": True})

    def _get_stats(self, q):
        if not self._authed():
            return self._json(401, {"ok": False, "error": "unauthorized"})
        try:
            days = min(int((q.get("days") or ["30"])[0]), 365)
        except ValueError:
            days = 30
        site = clean((q.get("site") or [""])[0], 20)
        where = "date(created_at) >= date('now','localtime', ?)"
        args = [f"-{days} days"]
        if site in ALLOWED_SITES:
            where += " AND site=?"; args.append(site)

        def rows(sql, extra=()):
            return [dict(r) for r in db.execute(sql, args + list(extra)).fetchall()]

        with db_lock:
            pv_total = db.execute(
                f"SELECT COUNT(*) FROM pageviews WHERE {where}", args).fetchone()[0]
            visitors = db.execute(
                f"SELECT COUNT(DISTINCT ip_h) FROM pageviews WHERE {where}", args).fetchone()[0]
            pv_hoje = db.execute(
                f"SELECT COUNT(*) FROM pageviews WHERE date(created_at)=date('now','localtime')"
                + (" AND site=?" if site in ALLOWED_SITES else ""),
                ([site] if site in ALLOWED_SITES else [])).fetchone()[0]
            by_day = rows(
                f"SELECT date(created_at) d, COUNT(*) n, COUNT(DISTINCT ip_h) u "
                f"FROM pageviews WHERE {where} GROUP BY d ORDER BY d")
            top_pages = rows(
                f"SELECT page, COUNT(*) n FROM pageviews WHERE {where} "
                f"GROUP BY page ORDER BY n DESC LIMIT 12")
            top_fontes = rows(
                f"SELECT fonte, COUNT(*) n, COUNT(DISTINCT ip_h) u "
                f"FROM pageviews WHERE {where} GROUP BY fonte ORDER BY n DESC LIMIT 12")
            leads_rows = rows(
                f"SELECT fonte, COUNT(*) n FROM leads WHERE {where} "
                f"GROUP BY fonte ORDER BY n DESC")
            leads_total = db.execute(
                f"SELECT COUNT(*) FROM leads WHERE {where}", args).fetchone()[0]
            leads_por_origem = rows(
                f"SELECT origem, COUNT(*) n FROM leads WHERE {where} GROUP BY origem")
        return self._json(200, {
            "ok": True, "days": days,
            "pv_total": pv_total, "visitors": visitors, "pv_hoje": pv_hoje,
            "leads_total": leads_total,
            "by_day": by_day, "top_pages": top_pages,
            "top_fontes": top_fontes, "leads_fontes": leads_rows,
            "leads_origem": leads_por_origem,
        })

    def _login(self):
        ip = self._ip()
        now = time.time()
        fails = [t for t in login_fails.get(ip, []) if now - t < 600]
        login_fails[ip] = fails
        if len(fails) >= 8:
            return self._json(429, {"ok": False, "error": "too_many_attempts"})
        data = self._body()
        if not isinstance(data, dict):
            return self._json(400, {"ok": False, "error": "invalid_body"})
        user = clean(data.get("user"), 100)
        pw = data.get("pass") or ""
        ok = (
            ADMIN_USER and ADMIN_PASS
            and secrets.compare_digest(user, ADMIN_USER)
            and secrets.compare_digest(str(pw), ADMIN_PASS)
        )
        if not ok:
            fails.append(now)
            return self._json(401, {"ok": False, "error": "invalid_credentials"})
        login_fails.pop(ip, None)
        token = secrets.token_hex(24)
        with db_lock:
            db.execute("DELETE FROM tokens WHERE expires < ?", (now,))
            db.execute("INSERT INTO tokens(token,expires) VALUES(?,?)", (token, now + TOKEN_TTL))
            db.commit()
        return self._json(200, {"ok": True, "token": token, "expires_in": TOKEN_TTL})

    def _get_leads(self, q, csv_mode=False):
        if not self._authed():
            return self._json(401, {"ok": False, "error": "unauthorized"})
        site = clean((q.get("site") or [""])[0], 20)
        term = clean((q.get("q") or [""])[0], 100)
        date_from = clean((q.get("from") or [""])[0], 10)
        date_to = clean((q.get("to") or [""])[0], 10)
        try:
            limit = min(int((q.get("limit") or ["500"])[0]), 2000)
        except ValueError:
            limit = 500
        sql, args = "SELECT * FROM leads WHERE 1=1", []
        if site in ALLOWED_SITES:
            sql += " AND site=?"; args.append(site)
        if term:
            sql += " AND (nome LIKE ? OR email LIKE ? OR empresa LIKE ? OR mensagem LIKE ?)"
            like = f"%{term}%"; args += [like] * 4
        if date_from:
            sql += " AND date(created_at) >= date(?)"; args.append(date_from)
        if date_to:
            sql += " AND date(created_at) <= date(?)"; args.append(date_to)
        sql += " ORDER BY id DESC LIMIT ?"; args.append(limit)
        with db_lock:
            rows = [dict(r) for r in db.execute(sql, args).fetchall()]
            total = db.execute("SELECT COUNT(*) FROM leads").fetchone()[0]
        if csv_mode:
            buf = io.StringIO()
            w = csv.writer(buf)
            w.writerow(["id", "created_at", "site", "nome", "email", "telefone",
                        "empresa", "segmento", "mensagem", "origem", "page", "lang"])
            for r in rows:
                w.writerow([r.get(c, "") for c in
                            ("id", "created_at", "site", "nome", "email", "telefone",
                             "empresa", "segmento", "mensagem", "origem", "page", "lang")])
            self._send(200, "﻿" + buf.getvalue(), "text/csv; charset=utf-8")
            return
        return self._json(200, {"ok": True, "total": total, "count": len(rows), "leads": rows})


if __name__ == "__main__":
    print(f"leads-api ouvindo em :8000 | db={DB_PATH}", flush=True)
    ThreadingHTTPServer(("0.0.0.0", 8000), H).serve_forever()
