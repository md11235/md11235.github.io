import http.server
import os
import socketserver

def run():
    port = int(os.environ.get("PORT", 8080))
    server_address = ("", port)
    handler = http.server.SimpleHTTPRequestHandler
    with socketserver.TCPServer(server_address, handler) as httpd:
        print(f"Serving HTTP on 0.0.0.0 port {port} ...")
        httpd.serve_forever()

if __name__ == "__main__":
    run()
