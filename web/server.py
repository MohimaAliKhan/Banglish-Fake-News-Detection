import json
import sys
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = PROJECT_ROOT / "src"
WEB_DIR = PROJECT_ROOT / "web"

sys.path.insert(0, str(SRC_DIR))
from web_evidence import search_web_evidence  # noqa: E402


class ReusableServer(ThreadingHTTPServer):
    allow_reuse_address = True


class EvidenceHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(WEB_DIR), **kwargs)

    def send_json(self, status_code, payload):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        if self.path != "/evidence":
            self.send_json(404, {"error": "Not found"})
            return

        try:
            length = int(self.headers.get("Content-Length", "0"))
            if length > 200_000:
                self.send_json(413, {"error": "The submitted text is too large."})
                return
            payload = json.loads(self.rfile.read(length).decode("utf-8") or "{}")
            claim = str(payload.get("text", "")).strip()
            if not claim:
                self.send_json(400, {"error": "Please enter a Bangla or Banglish claim."})
                return

            evidence = search_web_evidence(claim, "future_work")
            self.send_json(200, {"claim": claim, "web_evidence": evidence})
        except Exception as exc:
            self.send_json(500, {"error": str(exc)})


def main():
    host, port = "0.0.0.0", 8504
    server = ReusableServer((host, port), EvidenceHandler)
    print(f"Web Evidence demo running at http://127.0.0.1:{port}")
    print("Press CTRL+C to stop the server.")
    server.serve_forever()


if __name__ == "__main__":
    main()
