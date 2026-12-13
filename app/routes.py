from urllib.parse import parse_qs

from .filters import filter_reports
from .http import json_response, respond
from .presentation import serialize_reports
from .store import all_reports
from .summary import count_by_state
from .ui import render_board


def application(environ, start_response):
    path = environ.get("PATH_INFO", "/")
    if environ.get("REQUEST_METHOD", "GET") != "GET":
        return json_response(start_response, "405 Method Not Allowed", {"error": "GET only"})
    if path == "/":
        return respond(start_response, "200 OK", "text/html; charset=utf-8", render_board().encode())
    if path == "/health":
        return json_response(start_response, "200 OK", {"status": "ok"})
    if path == "/api/summary":
        return json_response(start_response, "200 OK", {"by_state": count_by_state(all_reports())})
    if path == "/api/reports":
        query = parse_qs(environ.get("QUERY_STRING", ""))
        reports = filter_reports(
            all_reports(), query.get("state", [""])[0], query.get("trail", [""])[0]
        )
        return json_response(start_response, "200 OK", {"reports": serialize_reports(reports)})
    return json_response(start_response, "404 Not Found", {"error": "not found"})
