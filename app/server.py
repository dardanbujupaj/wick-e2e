import http.server, os
class H(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200); self.end_headers(); self.wfile.write(f"m1796721405 {os.environ.get('GREETING','')}\n".encode())
http.server.HTTPServer(("", 9000), H).serve_forever()
