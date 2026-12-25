"""Lokal baxış: bu qovluqdakı fayllar, qalanı (şəkil, menyu API-si) canlı saytdan, yalnız GET."""
import http.server, pathlib, urllib.request, urllib.error
D = pathlib.Path(__file__).parent; P = '/menu/rococo/'; T = {'html':'text/html; charset=utf-8','css':'text/css','js':'text/javascript'}
class H(http.server.BaseHTTPRequestHandler):
    def do_GET(s):
        n = s.path.split('?')[0].removeprefix(P) or 'index.html'
        if s.path.startswith(P) and n in ('index.html','ny.css','ny.js'): c, ct, b = 200, T[n.split('.')[-1]], (D/n).read_bytes()
        else:
            try:
                r = urllib.request.urlopen(urllib.request.Request('https://rococo.dftpos.com'+s.path, headers={'User-Agent':'Mozilla/5.0'}), timeout=20); c, ct, b = r.status, r.headers.get('Content-Type',''), r.read()
            except urllib.error.HTTPError as e: c, ct, b = e.code, 'text/plain', b''
        s.send_response(c); s.send_header('Content-Type', ct); s.send_header('Cache-Control','no-store'); s.end_headers(); s.wfile.write(b)
    def log_message(s,*a): pass
http.server.ThreadingHTTPServer(('127.0.0.1',5836), H).serve_forever()
