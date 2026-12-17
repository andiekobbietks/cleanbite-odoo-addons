import hashlib
import json
import socket
import ssl
import statistics
import time
import urllib.request

HOST = "test-install.blindsidenetworks.com"
socket.setdefaulttimeout(8)

print("== DNS ==")
ips = set()
for _ in range(10):
    try:
        for info in socket.getaddrinfo(HOST, 443, proto=socket.IPPROTO_TCP):
            ips.add(info[4][0])
    except Exception as e:
        print("resolve fail:", type(e).__name__)
print("DISTINCT_IPS", len(ips))
for ip in sorted(ips):
    try:
        rev = socket.gethostbyaddr(ip)[0]
    except Exception:
        rev = "?"
    print("IP", ip, "REVERSE", rev)

print("== TLS CERT per IP ==")
ctx = ssl.create_default_context()
for ip in sorted(ips):
    try:
        raw = socket.create_connection((ip, 443), timeout=8)
        tls = ctx.wrap_socket(raw, server_hostname=HOST)
        cert = tls.getpeercert()
        subj = dict(x[0] for x in cert.get("subject", ()))
        iss = dict(x[0] for x in cert.get("issuer", ()))
        san = [v for k, v in cert.get("subjectAltName", ()) if k == "DNS"]
        print("CERT", ip, "CN=", subj.get("commonName"), "ISSUER=", iss.get("organizationName"), iss.get("commonName"), "NOTAFTER=", cert.get("notAfter"), "SAN=", san[:4])
        tls.close()
    except Exception as e:
        print("CERT_FAIL", ip, type(e).__name__)

print("== RTT SAMPLES (TCP+TLS handshake, hostname) ==")
samples = []
for _ in range(30):
    try:
        t0 = time.perf_counter()
        raw = socket.create_connection((HOST, 443), timeout=8)
        tls = ctx.wrap_socket(raw, server_hostname=HOST)
        dt = (time.perf_counter() - t0) * 1000.0
        samples.append(dt)
        tls.close()
    except Exception:
        pass
    time.sleep(0.2)
if samples:
    s = sorted(samples)
    def pct(p):
        idx = min(len(s) - 1, int(round((p / 100.0) * (len(s) - 1))))
        return round(s[idx], 1)
    print("RTT_N", len(samples))
    print("RTT_MIN_MS", round(min(samples), 1))
    print("RTT_MEDIAN_MS", round(statistics.median(samples), 1))
    print("RTT_MEAN_MS", round(statistics.fmean(samples), 1))
    print("RTT_P95_MS", pct(95))
    print("RTT_MAX_MS", round(max(samples), 1))
    print("RTT_STDEV_MS", round(statistics.pstdev(samples), 1) if len(samples) > 1 else 0)

print("== HTTP HEADERS ==")
for path in ("/", "/bigbluebutton/api/getApiVersion"):
    try:
        req = urllib.request.Request("https://" + HOST + path, method="GET")
        with urllib.request.urlopen(req, timeout=10) as r:
            print("HTTP", path, r.status, "Server:", r.headers.get("Server"), "Date:", r.headers.get("Date"))
    except Exception as e:
        print("HTTP_FAIL", path, type(e).__name__, str(e)[:120])

print("== IPINFO ==")
for ip in sorted(ips):
    try:
        with urllib.request.urlopen("https://ipinfo.io/" + ip + "/json", timeout=8) as r:
            d = json.load(r)
        print("IPINFO", ip, d.get("city"), d.get("region"), d.get("country"), "|", d.get("org"), "| loc", d.get("loc"))
    except Exception as e:
        print("IPINFO_FAIL", ip, type(e).__name__)
