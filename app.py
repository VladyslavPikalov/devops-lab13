from http.server import BaseHTTPRequestHandler, HTTPServer

MESSAGE = "Hello DevOps v1!"

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/plain; charset=utf-8")
        self.end_headers()
        self.wfile.write(MESSAGE.encode("utf-8"))

if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 5000), Handler)
    print("Server running on port 5000...")
    server.serve_forever()
