# SPDX-License-Identifier: GPL-3.0-only
"""Exercise two local test origins. No payment network or card numbers are used."""
import json
from contextlib import contextmanager
from html.parser import HTMLParser
from http.client import HTTPConnection
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
import tempfile
from threading import Thread
from urllib.parse import parse_qs, urlencode, urlsplit

from dev.dev import ROOT


class FixtureHandler(BaseHTTPRequestHandler):
    def log_message(self, *_):
        pass

    def redirect(self, url):
        self.send_response(303)
        self.send_header("Location", url)
        self.end_headers()


@contextmanager
def local_origin(handler):
    with HTTPServer(("127.0.0.1", 0), handler) as server:
        thread = Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            yield f"http://127.0.0.1:{server.server_port}"
        finally:
            server.shutdown()
            thread.join()


class EntryForm(HTMLParser):
    def __init__(self):
        super().__init__()
        self.actions = []
        self.fields = []

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if tag == "form" and attributes.get("method") == "post":
            self.actions.append(attributes.get("action"))
        if tag == "input":
            self.fields.append(attributes.get("name"))


def request(method, url, fields=None):
    target = urlsplit(url)
    if target.scheme != "http" or target.hostname != "127.0.0.1":
        raise ValueError("Only loopback fixture origins are supported")
    connection = HTTPConnection(target.hostname, target.port, timeout=5)
    try:
        connection.request(method, target.path + ("?" + target.query if target.query else ""),
                           body=urlencode(fields) if fields else None)
        response = connection.getresponse()
        return response.status, response.getheader("Location"), response.read().decode()
    finally:
        connection.close()


def exercise():
    cases = {"SIM-A": ("FIXTURE-ACCEPT", "SIM-TX-A", "accepted"),
             "SIM-B": ("FIXTURE-DECLINE", "SIM-TX-B", "declined")}
    records, ingress, provider_entries = {}, [], []

    class Merchant(FixtureHandler):
        def do_GET(self):
            ingress.append(["GET", self.path])
            path = urlsplit(self.path)
            fields = parse_qs(path.query)
            order = fields.get("order", [None])[0]
            if order not in cases:
                self.send_error(404)
            elif path.path == "/checkout" and set(fields) == {"order"}:
                self.redirect(f"{provider}/entry?order={order}")
            elif path.path == "/return" and set(fields) == {"order", "reference", "outcome"}:
                records[order] = {key: fields[key][0] for key in ("reference", "outcome")}
                self.send_response(200)
                self.end_headers()
                self.wfile.write(json.dumps(records[order]).encode())
            else:
                self.send_error(400)

    class Provider(FixtureHandler):
        def do_GET(self):
            order = parse_qs(urlsplit(self.path).query).get("order", [None])[0]
            if self.path != f"/entry?order={order}" or order not in cases:
                self.send_error(404)
                return
            self.send_response(200)
            self.end_headers()
            self.wfile.write((f'<form method="post" action="{provider}/submit?order={order}">'
                              '<input name="test_entry"></form>').encode())

        def do_POST(self):
            order = parse_qs(urlsplit(self.path).query).get("order", [None])[0]
            entry = parse_qs(self.rfile.read(int(self.headers["Content-Length"])).decode())
            if (order not in cases or self.path != f"/submit?order={order}"
                    or entry != {"test_entry": [cases[order][0]]}):
                self.send_error(400)
                return
            provider_entries.append(order)
            _, reference, outcome = cases[order]
            self.redirect(f"{merchant}/return?" + urlencode(dict(order=order, reference=reference, outcome=outcome)))

    expected_ingress = []
    with local_origin(Merchant) as merchant, local_origin(Provider) as provider:
        for order, (marker, reference, outcome) in cases.items():
            status, entry_url, _ = request("GET", f"{merchant}/checkout?order={order}")
            if status != 303 or entry_url != f"{provider}/entry?order={order}":
                raise ValueError("Checkout did not hand off to the provider")
            status, _, page = request("GET", entry_url)
            form = EntryForm()
            form.feed(page)
            if status != 200 or form.actions != [f"{provider}/submit?order={order}"] or form.fields != ["test_entry"]:
                raise ValueError("Entry form did not belong exclusively to the provider")
            status, callback, _ = request("POST", form.actions[0], {"test_entry": marker})
            query = urlencode(dict(order=order, reference=reference, outcome=outcome))
            if status != 303 or callback != f"{merchant}/return?{query}":
                raise ValueError("Unexpected provider result")
            status, _, receipt = request("GET", callback)
            if status != 200 or json.loads(receipt) != {"reference": reference, "outcome": outcome}:
                raise ValueError("Merchant receipt did not match the provider result")
            expected_ingress.extend([["GET", f"/checkout?order={order}"], ["GET", f"/return?{query}"]])
    if ingress != expected_ingress or provider_entries != list(cases):
        raise ValueError("Observed checkout traffic differs from the reviewed flow")
    return {"scope": "two-origin loopback checkout fixture", "provider_submissions": provider_entries,
            "merchant_requests": ingress, "merchant_receipts": records,
            "acceptance": [{"entry_ref": ref, "status": "PASS_IN_FIXTURE"} for ref in ("A:2", "B:2")]}


if __name__ == "__main__":
    evidence = ROOT / "run_data"
    evidence.mkdir(exist_ok=True)
    run = Path(tempfile.mkdtemp(prefix="checkout-", dir=evidence))
    result = run / "result.json"
    result.write_text(json.dumps(exercise(), indent=2) + "\n")
    print("PASS:", result.relative_to(ROOT))
