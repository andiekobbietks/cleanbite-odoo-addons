#!/usr/bin/env python3
"""Fake BBB API for CleanBite demo (synthetic). Not a real BBB server."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs
import json, hashlib, time, pathlib

ROOT = pathlib.Path(__file__).parent
MEETINGS = {}

def xml_ok(**fields):
    body = ["<response>", "<returncode>SUCCESS</returncode>"]
    for k, v in fields.items():
        body.append(f"<{k}>{v}</{k}>")
    body.append("</response>")
    return "\n".join(body).encode("utf-8")

def xml_fail(msg="missing parameters"):
    return f"<response><returncode>FAILED</returncode><message>{msg}</message></response>".encode("utf-8")

class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):
        pass

    def _send(self, code, body, content_type="text/xml; charset=utf-8"):
        self.send_response(code)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        u = urlparse(self.path)
        q = {k: v[0] for k, v in parse_qs(u.query).items()}
        if u.path == "/":
            body = (ROOT / "index.html").read_bytes()
            return self._send(200, body, "text/html; charset=utf-8")
        if u.path == "/state.json":
            return self._send(200, json.dumps({"meetings": MEETINGS}).encode(), "application/json")
        if u.path == "/bigbluebutton/api/create":
            name = q.get("name", "CleanBite consultation")
            meeting_id = q.get("meetingID") or "cb-" + hashlib.sha1(name.encode()).hexdigest()[:8]
            attendee_pw = q.get("attendeePW", "ap")
            moderator_pw = q.get("moderatorPW", "mp")
            MEETINGS[meeting_id] = {
                "meetingID": meeting_id,
                "name": name,
                "attendeePW": attendee_pw,
                "moderatorPW": moderator_pw,
                "running": True,
                "createTime": int(time.time() * 1000),
            }
            return self._send(200, xml_ok(
                meetingID=meeting_id, internalMeetingID="int-"+meeting_id,
                createTime=MEETINGS[meeting_id]["createTime"], createDate="2026-12-16T22:00:00Z",
                attendeePW=attendee_pw, moderatorPW=moderator_pw, hasBeenForciblyEnded="false"
            ))
        if u.path == "/bigbluebutton/api/join":
            meeting_id = q.get("meetingID", "")
            full = q.get("fullName", "Guest")
            role = q.get("role", "attendee")
            if meeting_id not in MEETINGS:
                return self._send(404, xml_fail("meeting not found"))
            html = f"""<!doctype html><html><head><meta charset='utf-8'><title>BBB Join (Fake)</title>
            <style>body{{font-family:Segoe UI,Arial,sans-serif;background:#1f2f24;color:#fff;padding:40px}}
            .card{{max-width:700px;margin:0 auto;background:#2f4638;padding:24px;border-radius:12px}}
            a{{color:#b0d163}}</style></head><body><div class='card'>
            <h1>Fake BBB room joined</h1>
            <p><strong>Meeting:</strong> {MEETINGS[meeting_id]['name']}</p>
            <p><strong>User:</strong> {full}</p>
            <p><strong>Role:</strong> {role}</p>
            <p><strong>Meeting ID:</strong> {meeting_id}</p>
            <p>This is a local fake BBB join page for demo only. No real BBB server.</p>
            <p><a href='/'>Back to CleanBite demo</a></p></div></body></html>""".encode()
            return self._send(200, html, "text/html; charset=utf-8")
        if u.path == "/bigbluebutton/api/isMeetingRunning":
            mid = q.get("meetingID", "")
            running = "true" if mid in MEETINGS and MEETINGS[mid].get("running") else "false"
            return self._send(200, f"<response><returncode>SUCCESS</returncode><running>{running}</running></response>".encode())
        if u.path == "/bigbluebutton/api/getMeetingInfo":
            mid = q.get("meetingID", "")
            if mid not in MEETINGS:
                return self._send(404, xml_fail("notFound"))
            m = MEETINGS[mid]
            return self._send(200, xml_ok(meetingName=m["name"], meetingID=mid, participantCount=2, moderatorCount=1, running="true"))
        # static files
        f = (ROOT / u.path.lstrip("/")).resolve()
        if ROOT in f.parents and f.exists() and f.is_file():
            ctype = "text/plain"
            if f.suffix == ".html": ctype = "text/html; charset=utf-8"
            if f.suffix == ".css": ctype = "text/css"
            if f.suffix == ".js": ctype = "application/javascript"
            if f.suffix == ".png": ctype = "image/png"
            return self._send(200, f.read_bytes(), ctype)
        self._send(404, b"not found", "text/plain")

if __name__ == "__main__":
    port = 8765
    server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    print(f"Fake BBB demo running at http://127.0.0.1:{port}/")
    server.serve_forever()
