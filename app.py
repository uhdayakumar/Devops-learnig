from http.server import BaseHTTPRequestHandler, HTTPServer

HOST = '0.0.0.0'
PORT = 8080

class SimpleHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/plain; charset=utf-8')
        self.end_headers()
        self.wfile.write(b"DevOps learning container is running\n")

if __name__ == '__main__':
    server = HTTPServer((HOST, PORT), SimpleHandler)
    print(f"Server listening on http://{HOST}:{PORT}")
    server.serve_forever()
