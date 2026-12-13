"""Single-task loopback dashboard. No credentials in URLs, cookies, or logs."""

import argparse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import re
import secrets
import sys
import threading


ASSETS = Path(__file__).with_name("dashboard_assets")
PAGES = {
    "/": ("index.html", "text/html"),
    "/app.css": ("app.css", "text/css"),
    "/app.js": ("app.js", "text/javascript"),
}
# Never expose the complete checkpoint or arbitrary new controller fields.
FIELDS = (
    "project objective active available providers selected completed pending checkpoint "
    "switches tokens cost budget errors tests status task_id next_action recommendation "
    "cooldowns resume_at"
).split()


class Session:
    def __init__(self, factory, enable_control=False):
        self.factory = factory
        self.enabled = enable_control
        self.lock = threading.Lock()
        self.worker = None
        self.failed = False

    def running(self):
        return self.worker is not None and self.worker.is_alive()

    def view(self):
        with self.lock:
            state = self.factory().status()
            metrics = [{k: row[k] for k in ('provider','model','role','elapsed_ms','outcome','chars','cost','tokens')
                        if k in row} for row in state.get('usage', [])[-30:]]
            return dict(metrics=metrics, **{k: state.get(k) for k in FIELDS}, controls=self.enabled,
                        worker=self.running(), failed=self.failed)

    def _run(self):
        try:
            self.factory().run()
        except Exception:
            # Never send provider errors or tracebacks to the browser.
            with self.lock:
                self.failed = True

    def dispatch(self, payload):
        if not self.enabled:
            return 403
        if not isinstance(payload, dict):
            return 400
        action = payload.get("action")
        if action not in ("start", "resume", "pause", "stop", "select"):
            return 400
        if set(payload) != ({"action", "agent"} if action == "select" else {"action"}):
            return 400
        with self.lock:
            controller = self.factory()
            state = controller.status()
            if action in ("start", "resume"):
                allowed = ("ready",) if action == "start" else ("paused", "waiting", "running", "stopped")
                if self.running() or state.get("status") not in allowed or not state.get("pending"):
                    return 409
                self.failed = False
                self.worker = threading.Thread(target=self._run, daemon=False)
                self.worker.start()
            elif action == "select":
                agent = payload["agent"]
                if not isinstance(agent, str) or agent not in state["providers"]:
                    return 400
                if self.running() or state.get("active"):
                    return 409
                controller.control(action, agent)
            else:
                controller.control(action)
        return 202


class Dashboard(ThreadingHTTPServer):
    def __init__(self, session):
        super().__init__(("127.0.0.1", 0), Handler)
        self.address = f"127.0.0.1:{self.server_port}"
        self.origin = "http://" + self.address
        self.key = secrets.token_urlsafe(32)
        self.session = session

    def handle_error(self, request, client_address):
        # Ignore disconnected clients without logging private request data.
        pass


class Handler(BaseHTTPRequestHandler):
    timeout = 5

    def log_message(self, *args):
        pass

    def reply(self, status, content=b"", mime="text/plain"):
        self.send_response(status)
        self.send_header("Content-Type", mime + "; charset=utf-8")
        self.send_header("Content-Length", str(len(content)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("X-Frame-Options", "DENY")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("Content-Security-Policy",
                         "default-src 'none'; script-src 'self'; style-src 'self'; "
                         "connect-src 'self'; frame-ancestors 'none'; base-uri 'none'; form-action 'none'")
        self.end_headers()
        self.wfile.write(content)

    def local(self):
        return (self.headers.get_all("Host") == [self.server.address] and
                self.headers.get_all("Origin", [self.server.origin]) == [self.server.origin] and
                self.headers.get("Sec-Fetch-Site", "none") in ("none", "same-origin"))

    def authenticated(self):
        key = self.headers.get("X-Session", "")
        return key.isascii() and secrets.compare_digest(key, self.server.key)

    def do_GET(self):
        if not self.local():
            return self.reply(403)
        if self.path in PAGES:
            filename, content_type = PAGES[self.path]
            return self.reply(200, (ASSETS / filename).read_bytes(), content_type)
        if self.path != "/state":
            return self.reply(404)
        if not self.authenticated():
            return self.reply(403)
        try:
            data = json.dumps(self.server.session.view(), allow_nan=False).encode()
        except Exception:
            return self.reply(409)
        self.reply(200, data, "application/json")

    def do_POST(self):
        if not (self.local() and self.authenticated() and
                self.headers.get("Origin") == self.server.origin):
            return self.reply(403)
        if self.path != "/control":
            return self.reply(404)
        if self.headers.get_content_type() != "application/json":
            return self.reply(415)
        sizes = self.headers.get_all("Content-Length", [])
        if ("Transfer-Encoding" in self.headers or len(sizes) != 1 or
                not re.fullmatch("[0-9]{1,4}", sizes[0]) or int(sizes[0]) > 512):
            return self.reply(413)
        try:
            body = json.loads(self.rfile.read(int(sizes[0])))
        except ValueError:
            return self.reply(400)
        try:
            result = self.server.session.dispatch(body)
        except Exception:
            return self.reply(409)
        self.reply(result)


def main():
    from orchestration import Controller
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("state_dir", type=Path)
    parser.add_argument("task_id")
    parser.add_argument("--enable-control", action="store_true",
                        help="Allow task controls using previously authorized providers")
    args = parser.parse_args()
    if not sys.stdout.isatty():
        parser.error("Use an interactive, private terminal for the temporary key.")
    if not re.fullmatch(r"[A-Za-z0-9_-]{1,64}", args.task_id):
        parser.error("Invalid task ID")
    session = Session(lambda: Controller(args.state_dir, args.task_id), args.enable_control)
    session.view()
    with Dashboard(session) as server:
        print(server.origin)
        print("Chave temporária / temporary key", server.key)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            if session.running():
                session.dispatch({"action": "stop"})
                session.worker.join()


if __name__ == "__main__":
    main()
