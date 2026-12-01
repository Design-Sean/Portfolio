# Lokal utvecklingsserver som säger åt webbläsaren att inte cacha filerna,
# så att ändringar i CSS/HTML syns direkt vid omladdning.
import http.server, sys

class NoCacheHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

port = int(sys.argv[1]) if len(sys.argv) > 1 else 8080
http.server.ThreadingHTTPServer(("", port), NoCacheHandler).serve_forever()
