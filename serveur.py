#!/usr/bin/env python3
"""Petit serveur HTTPS local pour AR Dessin (aucune dépendance, Python 3.7+)."""
import http.server
import os
import socket
import ssl
import sys

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8443
ROOT = os.path.dirname(os.path.abspath(__file__))


def local_ips():
    ips = set()
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("10.255.255.255", 1))  # aucun paquet envoyé, sert à trouver l'interface active
        ips.add(s.getsockname()[0])
        s.close()
    except OSError:
        pass
    try:
        for ip in socket.gethostbyname_ex(socket.gethostname())[2]:
            ips.add(ip)
    except OSError:
        pass
    return sorted(ip for ip in ips if not ip.startswith("127."))


class Handler(http.server.SimpleHTTPRequestHandler):
    extensions_map = dict(http.server.SimpleHTTPRequestHandler.extensions_map,
                          **{".webmanifest": "application/manifest+json", ".js": "text/javascript"})

    def __init__(self, *a, **k):
        # Ne sert que le dossier "app" : la clé du certificat reste hors de portée.
        super().__init__(*a, directory=os.path.join(ROOT, "app"), **k)

    def end_headers(self):
        self.send_header("Cache-Control", "no-cache")
        super().end_headers()

    def log_message(self, *a):
        pass


ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
ctx.load_cert_chain(os.path.join(ROOT, "cert.pem"), os.path.join(ROOT, "key.pem"))
httpd = http.server.ThreadingHTTPServer(("0.0.0.0", PORT), Handler)
httpd.socket = ctx.wrap_socket(httpd.socket, server_side=True)

print("\n  AR Dessin est en marche.\n")
print("  Sur le telephone (meme Wi-Fi), ouvrez :\n")
for ip in local_ips() or ["<adresse-IP-du-PC>"]:
    print("      https://%s:%d" % (ip, PORT))
print("\n  Au premier acces, acceptez l'avertissement de securite")
print("  (Parametres avances > Continuer vers le site).")
print("\n  Laissez cette fenetre ouverte. Ctrl+C pour arreter.\n")
try:
    httpd.serve_forever()
except KeyboardInterrupt:
    pass
