import json
from http.server import BaseHTTPRequestHandler, HTTPServer

ISSUES = [
    {"id": 1, "title": "Login timeout on retry", "severity": "High", "status": "Open"},
    {"id": 2, "title": "Checkout spinner hangs on retry", "severity": "Medium", "status": "Open"},
]


class TriageHandler(BaseHTTPRequestHandler):
    def _send_json(self, status_code: int, payload: dict | list) -> None:
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        if self.path == "/issues":
            self._send_json(200, ISSUES)
        elif self.path.startswith("/issues/"):
            issue_id = int(self.path.split("/")[-1])
            match = next((i for i in ISSUES if i["id"] == issue_id), None)
            if match:
                self._send_json(200, match)
            else:
                self._send_json(404, {"error": "Issue not found"})
        else:
            self._send_json(404, {"error": "Not found"})

    def do_POST(self) -> None:
        if self.path != "/issues":
            self._send_json(404, {"error": "Not found"})
            return
        length = int(self.headers.get("Content-Length", 0))
        data = json.loads(self.rfile.read(length) or b"{}")
        if not data.get("title"):
            self._send_json(400, {"error": "title is required"})
            return
        new_id = max((i["id"] for i in ISSUES), default=0) + 1
        created = {
            "id": new_id,
            "title": data["title"],
            "severity": data.get("severity", "Medium"),
            "status": data.get("status", "Open"),
        }
        ISSUES.append(created)
        self._send_json(201, created)

    def do_PUT(self) -> None:
        if not self.path.startswith("/issues/"):
            self._send_json(404, {"error": "Not found"})
            return
        issue_id = int(self.path.split("/")[-1])
        match = next((i for i in ISSUES if i["id"] == issue_id), None)
        if not match:
            self._send_json(404, {"error": "Issue not found"})
            return
        length = int(self.headers.get("Content-Length", 0))
        data = json.loads(self.rfile.read(length) or b"{}")
        match.update({k: v for k, v in data.items() if k in {"title", "severity", "status"}})
        self._send_json(200, match)

    def do_DELETE(self) -> None:
        if not self.path.startswith("/issues/"):
            self._send_json(404, {"error": "Not found"})
            return
        issue_id = int(self.path.split("/")[-1])
        idx = next((idx for idx, i in enumerate(ISSUES) if i["id"] == issue_id), None)
        if idx is None:
            self._send_json(404, {"error": "Issue not found"})
            return
        ISSUES.pop(idx)
        self._send_json(200, {"deleted": issue_id})


if __name__ == "__main__":
    server = HTTPServer(("127.0.0.1", 8000), TriageHandler)
    print("Triage API listening on http://127.0.0.1:8000")
    server.serve_forever()
