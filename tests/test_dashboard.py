"""Loopback integration checks with a deterministic controller, no model calls."""
from http.client import HTTPConnection
import json
import threading
import unittest

from orchestration.dashboard import Dashboard, Session


class Fixture:
    def __init__(self):
        self.controls = []
        self.started = threading.Event()
        self.finish = threading.Event()

    def status(self):
        return dict(status="ready", project="demo", providers=["one", "two"],
                    completed=[], pending=["test"], available=["one"],
                    internal="not exported", objective="<script>unsafe()</script>")

    def run(self):
        self.started.set()
        self.finish.wait(3)

    def control(self, action, agent=None):
        self.controls.append((action, agent))


class DashboardTests(unittest.TestCase):
    def setUp(self):
        self.task = Fixture()
        self.session = Session(lambda: self.task, True)
        self.http = Dashboard(self.session)
        self.server = threading.Thread(target=self.http.serve_forever, args=(0.02,))
        self.server.start()

    def tearDown(self):
        self.task.finish.set()
        self.http.shutdown()
        self.http.server_close()
        self.server.join()

    def request(self, path="/control", payload=None, **headers):
        client = HTTPConnection(self.http.address, timeout=3)
        auth = {"Origin": self.http.origin, "X-Session": self.http.key,
                "Content-Type": "application/json"}
        auth.update(headers)
        client.request("POST" if payload is not None else "GET", path,
                       None if payload is None else json.dumps(payload), auth)
        response = client.getresponse()
        data = response.read()
        client.close()
        return response.status, data, response.headers

    def test_no_key_in_assets_or_private_state(self):
        for url in ("/", "/app.js", "/app.css"):
            status, data, headers = self.request(url, **{"X-Session": ""})
            self.assertEqual(status, 200)
            self.assertNotIn(self.http.key.encode(), data)
            self.assertEqual(headers["Cache-Control"], "no-store")
            self.assertIn("frame-ancestors 'none'", headers["Content-Security-Policy"])
        status, data, _ = self.request("/state")
        self.assertEqual(status, 200)
        self.assertNotIn("internal", json.loads(data))
        self.assertIsNone(json.loads(data)["cost"])
        self.assertEqual(self.request("/../dashboard.py")[0], 404)

    def test_origin_key_and_host(self):
        for invalid in ({"Host": "external.invalid"}, {"X-Session": "wrong"},
                        {"Origin": "https://external.invalid"}, {"Sec-Fetch-Site": "cross-site"}):
            self.assertEqual(self.request("/state", **invalid)[0], 403)
            self.assertEqual(self.request(payload={"action": "start"}, **invalid)[0], 403)
        self.assertFalse(self.task.started.is_set())

    def test_read_only_and_provider_allowlist(self):
        self.session.enabled = False
        self.assertEqual(self.request(payload={"action": "start"})[0], 403)
        self.session.enabled = True
        for invalid in ({"action": "select", "agent": "outside"}, {"action": "run"},
                        {"action": "stop", "args": []}, ["pause"]):
            self.assertEqual(self.request(payload=invalid)[0], 400)
        self.assertEqual(self.request(payload={"action": "stop", "padding": "X"*512})[0], 413)
        self.assertFalse(self.task.controls)
        self.assertEqual(self.request(payload={"action": "select", "agent": "two"})[0], 202)
        self.assertEqual(self.task.controls, [("select", "two")])

    def test_busy_worker_remains_controllable(self):
        self.assertEqual(self.request(payload={"action": "start"})[0], 202)
        self.assertTrue(self.task.started.wait(1))
        self.assertEqual(self.request(payload={"action": "start"})[0], 409)
        self.assertEqual(self.request(payload={"action": "select", "agent": "two"})[0], 409)
        for action in ("pause", "stop"):
            self.assertEqual(self.request(payload={"action": action})[0], 202)
        self.assertEqual(self.task.controls, [("pause", None), ("stop", None)])

    def test_resume_only_after_checkpoint(self):
        self.assertEqual(self.request(payload={"action": "resume"})[0], 409)
        snapshot = self.task.status()
        self.task.status = lambda: dict(snapshot, status="paused")
        self.assertEqual(self.request(payload={"action": "resume"})[0], 202)
        self.assertTrue(self.task.started.wait(1))
