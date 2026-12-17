import hashlib
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

import os
SECRET = os.environ["BBB_DEMO_SECRET"]  # public demo secret via env only, never printed or committed
BASE = "https://test-install.blindsidenetworks.com/bigbluebutton/api"
MID = "cleanbite-probe-" + str(int(time.time()))


def call(name, params):
    qs = urllib.parse.urlencode(params)
    checksum = hashlib.sha1((name + qs + SECRET).encode()).hexdigest()
    url = BASE + "/" + name
    if qs or checksum:
        url += "?" + qs + ("&" if qs else "") + "checksum=" + checksum
    try:
        with urllib.request.urlopen(url, timeout=30) as r:
            body = r.read().decode("utf-8", errors="ignore")
    except Exception as e:
        print("CALL_FAIL", name, type(e).__name__, str(e)[:100], flush=True)
        return None
    try:
        root = ET.fromstring(body)
    except Exception:
        print("CALL_NONXML", name, body[:120], flush=True)
        return None
    print("==", name, flush=True)
    for el in root.iter():
        if el is root:
            continue
        if "PW" in el.tag or "password" in el.tag.lower():
            print(" ", el.tag, "= <hidden>", flush=True)
        elif el.text and el.text.strip():
            print(" ", el.tag, "=", el.text.strip()[:160], flush=True)
    return root


print("MEETING_ID", MID, flush=True)
call("getApiVersion", [])
call("create", [("name", "CleanBite spec probe (synthetic)"), ("meetingID", MID), ("attendeePW", "ap"), ("moderatorPW", "mp")])
call("isMeetingRunning", [("meetingID", MID)])
call("getMeetingInfo", [("meetingID", MID)])
call("end", [("meetingID", MID), ("password", "mp")])
call("isMeetingRunning", [("meetingID", MID)])
print("DONE", flush=True)
