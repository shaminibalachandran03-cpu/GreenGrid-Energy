import time, ipaddress
from flask import request, g, Response, abort
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
from app.app import app

L = ["method", "route", "status"]
REQ = Counter("http_requests_total", "HTTP requests", L)
LAT = Histogram("http_request_duration_seconds", "Response time", L)

@app.route("/metrics")
def metrics():
    if not ipaddress.ip_address(request.remote_addr).is_private:
        abort(404)
    return Response(generate_latest(), content_type=CONTENT_TYPE_LATEST)

@app.before_request
def start_timer():
    g.start = time.time()

@app.after_request
def record(resp):
    if request.path not in ("/metrics", "/health") and "start" in g:
        route = request.url_rule.rule if request.url_rule else "unmatched"
        REQ.labels(request.method, route, resp.status_code).inc()
        LAT.labels(request.method, route, resp.status_code).observe(time.time() - g.start)
    return resp
