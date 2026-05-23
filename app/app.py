import json
from http.server import BaseHTTPRequestHandler, HTTPServer


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        response = {
            "path": self.path,
            "x_forwarded_for": self.headers.get("X-Forwarded-For"),
            "remote_addr": self.client_address[0],
            "headers": {
                key: value for key, value in self.headers.items()
            },
        }

        body = json.dumps(response, indent=2).encode("utf-8")

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        print("%s - - %s" % (self.client_address[0], format % args))


if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 8000), Handler)
    print("Application is listening on port 8000")
    server.serve_forever()